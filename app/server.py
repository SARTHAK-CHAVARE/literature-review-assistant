import json
import threading
from contextlib import asynccontextmanager

import requests
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.db import get_connection
from app.worker import worker_loop

# ---------- background worker: starts and stops with the server ----------

stop_event = threading.Event()


@asynccontextmanager
async def lifespan(app):
    worker = threading.Thread(target=worker_loop, args=(stop_event,), daemon=True)
    worker.start()                     # runs once when the server starts
    yield                              # server handles requests here
    stop_event.set()                   # runs once when the server stops


app = FastAPI(title="Literature-Review Assistant", lifespan=lifespan)

JOB_COLUMNS = ["job_id", "topic", "status", "progress", "error", "created_at", "finished_at"]


class JobRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=200)


# ---------- web page ----------

@app.get("/")
def home():
    return FileResponse("static/index.html")


# ---------- health + old single review ----------

@app.get("/health")
def health():
    try:
        requests.get("http://localhost:11434/api/tags", timeout=2)       # Ollama's "list models" endpoint
        ollama = "up"
    except requests.exceptions.ConnectionError:
        ollama = "down"
    return {"api": "ok", "ollama": ollama}


@app.get("/reviews/latest")
def latest_review():
    try:
        with open("extractions.json", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="no review yet, run the pipeline first")


# ---------- jobs ----------

MAX_ACTIVE_JOBS = 5


@app.post("/jobs", status_code=201)
def create_job(req: JobRequest):
    topic = req.topic.strip()
    conn = get_connection()
    try:
        same = conn.execute(
            "SELECT job_id, status FROM jobs WHERE lower(topic) = lower(?) AND status IN ('queued', 'running')",
            (topic,),
        ).fetchone()
        if same:
            return {"job_id": same[0], "status": same[1]}          # already in progress: reuse it
        active = conn.execute(
            "SELECT COUNT(*) FROM jobs WHERE status IN ('queued', 'running')"
        ).fetchone()[0]
        if active >= MAX_ACTIVE_JOBS:
            raise HTTPException(status_code=429, detail="The queue is full. Please try again in a few minutes.")
        cur = conn.execute("INSERT INTO jobs (topic) VALUES (?)", (topic,))
        conn.commit()
        return {"job_id": cur.lastrowid, "status": "queued"}
    finally:
        conn.close()


@app.get("/jobs")
def list_jobs():
    conn = get_connection()
    try:
        rows = conn.execute(
            f"SELECT {', '.join(JOB_COLUMNS)} FROM jobs ORDER BY job_id DESC LIMIT 20"
        ).fetchall()
    finally:
        conn.close()
    return [dict(zip(JOB_COLUMNS, r)) for r in rows]


@app.get("/jobs/{job_id}")
def get_job(job_id: int):
    conn = get_connection()
    try:
        row = conn.execute(
            f"SELECT {', '.join(JOB_COLUMNS)} FROM jobs WHERE job_id = ?", (job_id,)
        ).fetchone()
    finally:
        conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail=f"job {job_id} not found")
    return dict(zip(JOB_COLUMNS, row))


@app.get("/jobs/{job_id}/review")
def get_review(job_id: int):
    conn = get_connection()
    try:
        row = conn.execute("SELECT status, result FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
    finally:
        conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail=f"job {job_id} not found")
    if row[0] != "done":
        raise HTTPException(status_code=409, detail=f"job {job_id} is {row[0]}, not done yet")
    return json.loads(row[1])


@app.get("/jobs/{job_id}/papers")
def get_job_papers(job_id: int):
    conn = get_connection()
    try:
        rows = conn.execute(
            """SELECT p.paper_id, p.title, p.published
               FROM job_papers jp
               JOIN papers p ON jp.paper_id = p.paper_id
               WHERE jp.job_id = ?
               ORDER BY p.published DESC""",
            (job_id,),
        ).fetchall()
    finally:
        conn.close()
    return [{"paper_id": r[0], "title": r[1], "published": r[2],
             "url": f"https://arxiv.org/abs/{r[0]}"} for r in rows]

class FeedbackRequest(BaseModel):
    rating: int = Field(ge=1, le=5)
    comment: str = Field(default="", max_length=500)


@app.post("/jobs/{job_id}/feedback", status_code=201)
def add_feedback(job_id: int, req: FeedbackRequest):
    conn = get_connection()
    try:
        row = conn.execute("SELECT status FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail=f"job {job_id} not found")
        if row[0] != "done":
            raise HTTPException(status_code=409, detail="you can only rate a finished table")
        conn.execute(
            "INSERT INTO feedback (job_id, rating, comment) VALUES (?, ?, ?)",
            (job_id, req.rating, req.comment.strip()),
        )
        conn.commit()
        return {"saved": True}
    finally:
        conn.close()