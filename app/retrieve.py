from app.db import get_connection
from app.embed import embed
from app.index import get_collection

def retrieve(question, k=5, paper_id=None, paper_ids=None):
    q_vec = embed(["search_query: " + question])[0]
    if paper_id:
        where = {"paper_id": paper_id}                      # one paper (used by gather_paper_chunks)
    elif paper_ids:
        where = {"paper_id": {"$in": list(paper_ids)}}      # only this job's papers
    else:
        where = None                                        # search everything (old behaviour)
    results = get_collection().query(query_embeddings=[q_vec.tolist()], n_results=k, where=where)
    hits = []
    for doc, meta, dist in zip(results["documents"][0], results["metadatas"][0], results["distances"][0]):
        hits.append({
            "paper_id": meta["paper_id"],
            "page_no": meta["page_no"],
            "similarity": 1 - dist,          # Chroma returns distance; distance = 1 - similarity
            "text": doc,
        })
    return hits

if __name__ == "__main__":
    conn = get_connection()
    question = "How much speedup does speculative decoding achieve?"
    for hit in retrieve(question):
        title = conn.execute("SELECT title FROM papers WHERE paper_id = ?", (hit["paper_id"],)).fetchone()[0]
        mark = "✔ speedup" if "speedup" in hit["text"].lower() else ""
        print(f"{hit['similarity']:.3f} | {title} | page {hit['page_no']} {mark}")
        print("    ", hit["text"][:200], "...")