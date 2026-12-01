import chromadb
from app.db import get_connection
from app.embed import embed

BATCH = 32      # embed 32 chunks per request instead of 946 at once

def get_collection():
    client = chromadb.PersistentClient(path="chroma_db")           # saved in a chroma_db folder
    return client.get_or_create_collection(
        "chunks", metadata={"hnsw:space": "cosine"}                 # use cosine, like your function
    )

if __name__ == "__main__":
    conn = get_connection()
    rows = conn.execute(
        "SELECT chunk_id, paper_id, page_no, text FROM chunks ORDER BY chunk_id"
    ).fetchall()
    collection = get_collection()

    for i in range(0, len(rows), BATCH):
        batch = rows[i:i + BATCH]
        texts = [r[3] for r in batch]
        vectors = embed(["search_document: " + t for t in texts])   
        collection.upsert(
            ids=[str(r[0]) for r in batch],                                              
            embeddings=vectors.tolist(),
            documents=texts,
            metadatas=[{"paper_id": r[1], "page_no": r[2]} for r in batch],
        )
        print(f"indexed {i + len(batch)} / {len(rows)}")