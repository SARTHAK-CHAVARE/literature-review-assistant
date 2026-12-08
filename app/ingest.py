from app.arxiv_search import search
from app.db import get_connection, create_tables

def get_author_id(conn, name):
    """Find the author by name; if they don't exist yet, insert them. Return their id."""
    row = conn.execute("SELECT author_id FROM authors WHERE name = ?", (name,)).fetchone()
    if row:
        return row[0]
    cur = conn.execute("INSERT INTO authors (name) VALUES (?)", (name,))
    return cur.lastrowid                    # the id SQLite just generated

def save_paper(conn, entry):
    paper_id = entry.id.split("/abs/")[-1]  # "http://arxiv.org/abs/2411.01234v1" -> "2411.01234v1"
    pdf_url = next((link.href for link in entry.links if link.get("type") == "application/pdf"), None)
    conn.execute(
        "INSERT OR IGNORE INTO papers (paper_id, title, abstract, published, pdf_url) VALUES (?, ?, ?, ?, ?)",
        (paper_id, entry.title, entry.summary, entry.published, pdf_url),
    )
    for position, author in enumerate(entry.authors, start=1):   # position = 1, 2, 3, ...
        author_id = get_author_id(conn, author.name)
        row = conn.execute("INSERT OR IGNORE INTO paper_authors (paper_id,author_id,position) VALUES(?,?,?)",(paper_id,author_id,position))
        # YOUR TURN: insert paper_id, author_id, position into paper_authors.
        # Use ? placeholders and INSERT OR IGNORE, like the papers insert above.
    return paper_id

if __name__ == "__main__":
    create_tables()
    papers = search("speculative decoding", max_results=20)
    with get_connection() as conn:          # saves (commits) everything at the end of this block
        for entry in papers:
            save_paper(conn, entry)
    print(f"saved {len(papers)} papers")