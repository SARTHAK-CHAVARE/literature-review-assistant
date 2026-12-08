import json
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.db import get_connection

app = FastAPI(title="Literature-Review Assistant")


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
        raise HTTPException(status_code=404, detail="no review yet, run the pipeline first")   # YOUR TURN

JOB_COLUMNS = ["job_id", "topic", "status", "progress", "error", "created_at", "finished_at"]


class JobRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=200)


@app.post("/jobs", status_code=201)
def create_job(req: JobRequest):
    conn = get_connection()
    try:
        cur = conn.execute("INSERT INTO jobs (topic) VALUES (?)", (req.topic.strip(),))
        conn.commit()
        return {"job_id": cur.lastrowid, "status": "queued"}
    finally:
        conn.close()


@app.get("/jobs")
def list_jobs():
    conn = get_connection()
    try:
        rows = conn.execute(
            f"SELECT {', '.join(JOB_COLUMNS)} FROM jobs ORDER BY job_id DESC LIMIT 20"     # YOUR TURN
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