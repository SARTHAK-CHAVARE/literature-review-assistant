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


def fetch_pdf_text(url):
    try:
        return extract_text(download_pdf(url))
    except Exception:
        base = url.rsplit("v", 1)[0]                    # .../pdf/2012.01380v3 -> .../pdf/2012.01380 (latest version)
        return extract_text(download_pdf(base))         # if this fails too, the error goes to the caller


def step_pdf(conn, ids, progress):
    rows = conn.execute(
        f"SELECT paper_id, pdf_url FROM papers WHERE paper_id IN ({placeholders(ids)}) "
        f"AND full_text IS NULL AND pdf_url IS NOT NULL",
        ids,
    ).fetchall()
    skipped = []
    for n, (paper_id, url) in enumerate(rows, start=1):
        progress(f"downloading PDFs {n}/{len(rows)}")
        try:
            text = fetch_pdf_text(url)
        except Exception as e:
            print(f"  skipped {paper_id}: {type(e).__name__}: {e}")
            skipped.append(paper_id)
            continue                                    # one bad PDF must not kill the job
        conn.execute("UPDATE papers SET full_text = ? WHERE paper_id = ?", (text, paper_id))
        conn.commit()
        time.sleep(3)                                   # arXiv rate limit
    return skipped


def step_chunk(conn, ids):
    for paper_id in ids:
        already = conn.execute("SELECT COUNT(*) FROM chunks WHERE paper_id = ?", (paper_id,)).fetchone()[0]
        if already > 0:
            continue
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
    new = [r for r in rows if str(r[0]) not in existing]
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


def papers_with_chunks(conn, ids):
    return [pid for pid in ids
            if conn.execute("SELECT 1 FROM chunks WHERE paper_id = ? LIMIT 1", (pid,)).fetchone()]


def run_pipeline(topic, max_papers=8, progress=print, job_id=None):
    from app.agent import workflow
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
        skipped = step_pdf(conn, ids, progress)
        progress("chunking")
        step_chunk(conn, ids)
        progress("indexing")
        added = step_index(conn, ids)
        usable = papers_with_chunks(conn, ids)          # only papers we could actually read
        if not usable:
            raise ValueError("none of the papers' PDFs could be downloaded")
        progress(f"indexed {added} new chunks, {len(skipped)} PDF(s) skipped; extracting {len(usable)} papers")
        result = workflow.invoke({"question": topic, "retries": 0, "paper_ids": usable})
        progress("done")
        return usable, result["extractions"]
    finally:
        conn.close()