import time
from app.arxiv_search import search
from app.db import get_connection
from app.ingest import save_paper
from app.pdf_text import download_pdf, extract_text
from app.chunker import chunk_paper
from app.index import get_collection
from app.embed import embed


def placeholders(ids):
    return ",".join("?" * len(ids))                    # 3 ids -> "?,?,?"


def step_ingest(conn, topic, max_papers):
    entries = search(topic, max_results=max_papers)
    ids = [save_paper(conn, e) for e in entries]
    conn.commit()
    return ids


def step_pdf(conn, ids, progress):
    rows = conn.execute(
        f"SELECT paper_id, pdf_url FROM papers WHERE paper_id IN ({placeholders(ids)}) "
        f"AND full_text IS NULL AND pdf_url IS NOT NULL",
        ids,
    ).fetchall()
    for n, (paper_id, url) in enumerate(rows, start=1):
        progress(f"downloading PDFs {n}/{len(rows)}")
        text = extract_text(download_pdf(url))
        conn.execute("UPDATE papers SET full_text = ? WHERE paper_id = ?", (text, paper_id))
        conn.commit()
        time.sleep(3)                                  # arXiv rate limit


def step_chunk(conn, ids):
    for paper_id in ids:
        already = conn.execute("SELECT COUNT(*) FROM chunks WHERE paper_id = ?", (paper_id,)).fetchone()[0]
        if already>0:                                                              
            continue                                   # chunked before, skip
        row = conn.execute("SELECT full_text FROM papers WHERE paper_id = ?", (paper_id,)).fetchone()
        if row and row[0]:
            chunk_paper(conn, paper_id, row[0])
    conn.commit()


def step_index(conn, ids):
    rows = conn.execute(
        f"SELECT chunk_id, paper_id, page_no, text FROM chunks WHERE paper_id IN ({placeholders(ids)})",
        ids,
    ).fetchall()
    collection = get_collection()
    existing = set(collection.get(ids=[str(r[0]) for r in rows])["ids"]) if rows else set()
    new = [r for r in rows if str(r[0]) not in existing]   # embed only what Chroma doesn't have
    for i in range(0, len(new), 32):
        batch = new[i:i + 32]
        vectors = embed(["search_document: " + r[3] for r in batch])
        collection.upsert(
            ids=[str(r[0]) for r in batch],
            embeddings=vectors.tolist(),
            documents=[r[3] for r in batch],
            metadatas=[{"paper_id": r[1], "page_no": r[2]} for r in batch],
        )
    return len(new)


def run_pipeline(topic, max_papers=8, progress=print, job_id=None):
    from app.agent import workflow                     # imported here: LangGraph is slow to load
    conn = get_connection()
    try:
        progress("searching arXiv")
        ids = step_ingest(conn, topic, max_papers)
        if not ids:
            raise ValueError(f"no arXiv papers found for '{topic}'")
        if job_id is not None:
            conn.executemany(
                "INSERT OR IGNORE INTO job_papers (job_id, paper_id) VALUES (?, ?)",
                [(job_id, pid) for pid in ids],
            )
            conn.commit()
        step_pdf(conn, ids, progress)
        progress("chunking")
        step_chunk(conn, ids)
        progress("indexing")
        added = step_index(conn, ids)
        progress(f"indexed {added} new chunks; extracting with the agent")
        result = workflow.invoke({"question": topic, "retries": 0, "paper_ids": ids})
        progress("done")
        return ids, result["extractions"]
    finally:
        conn.close()                                   # runs even if a step crashes


if __name__ == "__main__":
    ids, extractions = run_pipeline("retrieval augmented generation", max_papers=3)
    print(len(ids), "papers,", len(extractions), "extractions")