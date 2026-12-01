import re
from app.db import get_connection

CHUNK_WORDS = 300
OVERLAP_WORDS = 50

def clean(text):
    text = re.sub(r"-\n(\w)", r"\1", text)    # 1. "ex-\nploiting" -> "exploiting"
    text = re.sub(r"\s*\n\s*", " ", text)     # 2. any line break (+ nearby spaces) -> one space
    text = re.sub(r" {2,}", " ", text)        # 3. two or more spaces -> one
    return text.strip()                        # remove spaces at the very start and end


def split_into_chunks(words, size=CHUNK_WORDS, overlap=OVERLAP_WORDS):
    step = size - overlap                      # how far each new chunk moves forward
    chunks = []
    for start in range(0, len(words), step):   # start = 0, 250, 500, ...
        piece = words[start:start + size]      # up to 300 words from here
        chunks.append(" ".join(piece))         # list of words -> one string
        if start + size >= len(words):         # this chunk reached the end: stop
            break
    return chunks


def chunk_paper(conn, paper_id, full_text):
    chunk_index = 0
    pages = full_text.split("\f")                       # one string per page
    for page_no, page_text in enumerate(pages, start=1):
        words = clean(page_text).split()                # .split() with no argument splits on any whitespace
        if not words:                                   # empty page: skip
            continue
        for piece in split_into_chunks(words):
            conn.execute("INSERT INTO chunks(paper_id,chunk_index,page_no,text) VALUES (?,?,?,?)",(paper_id,chunk_index,page_no,piece))
            chunk_index += 1

if __name__ == "__main__":
    conn = get_connection()
    conn.execute("DELETE FROM chunks")                  # start fresh, so rerunning never duplicates
    papers = conn.execute(
        "SELECT paper_id, full_text FROM papers WHERE full_text IS NOT NULL"
    ).fetchall()
    for paper_id, full_text in papers:
        chunk_paper(conn, paper_id, full_text)
    conn.commit()
    print("total chunks:", conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0])