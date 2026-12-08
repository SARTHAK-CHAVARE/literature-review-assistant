import json
import requests
from fastapi import FastAPI, HTTPException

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