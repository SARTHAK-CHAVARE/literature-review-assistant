import time
import requests
import pymupdf
from app.db import get_connection

def download_pdf(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response.content

def extract_text(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    return "\f".join(page.get_text() for page in doc)    # \f = "form feed", the classic page-break character

if __name__ == "__main__":
    conn = get_connection()
    rows = conn.execute(
        "SELECT paper_id, pdf_url FROM papers WHERE full_text IS NULL AND pdf_url IS NOT NULL"
    ).fetchall()
    for paper_id, url in rows:
        print("downloading", paper_id)
        text = extract_text(download_pdf(url))
        conn.execute("UPDATE papers SET full_text = ? WHERE paper_id = ?", (text, paper_id))
        conn.commit()
        print("  characters:", len(text))
        time.sleep(3)