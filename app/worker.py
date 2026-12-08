import json
import time
import traceback
from app.db import get_connection
from app.pipeline import run_pipeline

POLL_SECONDS = 3


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())     # same format as SQLite's datetime('now')


def update_job(job_id, **fields):
    cols = ", ".join(f"{name} = ?" for name in fields)              # column names come from OUR code, values use ?
    conn = get_connection()
    try:
        conn.execute(f"UPDATE jobs SET {cols} WHERE job_id = ?", (*fields.values(), job_id))
        conn.commit()
    finally:
        conn.close()


def claim_next_job():
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT job_id, topic FROM jobs WHERE status = 'queued' ORDER BY job_id ASC LIMIT 1"   # YOUR TURN 1
        ).fetchone()
        if row is None:
            return None
        cur = conn.execute(
            "UPDATE jobs SET status = 'running', progress = 'starting' WHERE job_id = ? AND status = 'queued'",
            (row[0],),
        )
        conn.commit()
        return row if cur.rowcount == 1 else None                  # someone else claimed it -> skip
    finally:
        conn.close()


def run_one(job_id, topic):
    print(f"[worker] job {job_id} started: {topic}")
    try:
        ids, extractions = run_pipeline(topic, progress=lambda msg: update_job(job_id, progress=msg), job_id=job_id)
        update_job(job_id, status="done", progress="done",
                   result=json.dumps(extractions, ensure_ascii=False), finished_at=now())
        print(f"[worker] job {job_id} done: {len(extractions)} papers")
    except Exception as e:
        update_job(job_id, status="failed", error=f"{type(e).__name__}: {e}", finished_at=now())   # YOUR TURN 2
        print(f"[worker] job {job_id} failed")
        traceback.print_exc()


def worker_loop(stop_event):
    print("[worker] started")
    while not stop_event.is_set():
        job = claim_next_job()
        if job:
            run_one(*job)
        else:
            stop_event.wait(POLL_SECONDS)                          # sleep, but wake up instantly on shutdown