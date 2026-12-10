# Literature-Review Assistant

An agentic pipeline that searches arXiv, reads full papers, and builds a literature-review table
(problem, method, dataset, result, limitation) with **page citations**, running fully locally.

## Pipeline
arXiv API → SQLite (papers, authors, chunks) → PyMuPDF text extraction → chunking (300 words, 50 overlap)
→ embeddings (nomic-embed-text) → ChromaDB → LangGraph agent (Llama 3.1 8B via Ollama)

Agent graph: `retrieve → extract → check → (fix → check, max 1 retry) → write`

## Web app
![Literature-Review Assistant](docs/screenshot.png)

```bash
uvicorn app.server:app --reload      # then open http://127.0.0.1:8000
```
- Type a topic → a background worker searches arXiv, reads up to 8 papers and builds a cited table
- Jobs are stored in SQLite (`queued → running → done/failed`), run one at a time (one local GPU),
  and survive server restarts
- API docs at `/docs`: `POST /jobs`, `GET /jobs/{id}`, `/jobs/{id}/review`, `/jobs/{id}/papers`



## Evaluation (7 papers, 35 cells)
| Metric | Value |
| --- | --- |
| Citation faithfulness | 88% (22/25) |
| Coverage | 83% (29/35) |
| LLM-judge agreement with manual review | 72% → 92% |

The judge runs rule-based checks first (numbers must be on the cited page, the quote must exist on the page,
word overlap); the LLM judge only decides what's left.

## Run it
```bash
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
ollama pull llama3.1:8b && ollama pull nomic-embed-text
python -m app.db && python -m app.ingest && python -m app.pdf_text
python -m app.chunker && python -m app.index
python -m app.agent          # writes review.md
python -m app.eval_judge && python -m app.eval_metrics
```

## Status
Milestones 0–5 done (data pipeline, retrieval, agent, evaluation). Next: limitation-section retrieval, FastAPI web app.