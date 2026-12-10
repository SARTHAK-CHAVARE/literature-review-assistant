import json
import time
import traceback
import requests
from app.db import get_connection
from app.pipeline import run_pipeline

POLL_SECONDS = 3
OLLAMA_TAGS = "http://localhost:11434/api/tags"


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())


def update_job(job_id, **fields):
    cols = ", ".join(f"{name} = ?" for name in fields)
    conn = get_connection()
    try:
        conn.execute(f"UPDATE jobs SET {cols} WHERE job_id = ?", (*fields.values(), job_id))
        conn.commit()
    finally:
        conn.close()


def requeue_stuck_jobs():
    conn = get_connection()
    try:
        cur = conn.execute(
            "UPDATE jobs SET status = 'queued', progress = 're-queued after restart' "
            "WHERE status = 'running'"                                                # YOUR TURN
        )
        conn.commit()
        return cur.rowcount
    finally:
        conn.close()


def claim_next_job():
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT job_id, topic FROM jobs WHERE status = 'queued' ORDER BY job_id ASC LIMIT 1"
        ).fetchone()
        if row is None:
            return None
        cur = conn.execute(
            "UPDATE jobs SET status = 'running', progress = 'starting' WHERE job_id = ? AND status = 'queued'",
            (row[0],),
        )
        conn.commit()
        return row if cur.rowcount == 1 else None
    finally:
        conn.close()


def friendly_error(e):
    text = str(e)
    if isinstance(e, requests.exceptions.ConnectionError):
        if "11434" in text:
            return "Ollama is not running. Start Ollama, then submit the topic again."
        return "Could not reach arXiv or a PDF server. Check your internet and try again."
    if isinstance(e, requests.exceptions.Timeout):
        return "A download timed out (arXiv can be slow). Try again in a minute."
    if isinstance(e, ValueError):
        return text + ". Try a broader or differently worded topic."
    return f"Unexpected error: {type(e).__name__}: {text[:200]}"


def run_one(job_id, topic):
    print(f"[worker] job {job_id} started: {topic}")
    try:
        requests.get(OLLAMA_TAGS, timeout=2)               # fail fast: is Ollama up BEFORE we download anything?
        ids, extractions = run_pipeline(
            topic, progress=lambda msg: update_job(job_id, progress=msg), job_id=job_id
        )
        update_job(job_id, status="done", progress="done",
                   result=json.dumps(extractions, ensure_ascii=False), finished_at=now())
        print(f"[worker] job {job_id} done: {len(extractions)} papers")
    except Exception as e:
        update_job(job_id, status="failed", error=friendly_error(e), finished_at=now())
        print(f"[worker] job {job_id} failed")
        traceback.print_exc()                               # full details stay in the terminal for you


def worker_loop(stop_event):
    n = requeue_stuck_jobs()
    print(f"[worker] started ({n} stuck job(s) re-queued)")
    while not stop_event.is_set():
        job = claim_next_job()
        if job:
            run_one(*job)
        else:
            stop_event.wait(POLL_SECONDS)