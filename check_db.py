from app.db import get_connection

conn = get_connection()

# Step 1: see a few real paper ids
for row in conn.execute("SELECT paper_id, title FROM papers LIMIT 3"):
    print(row)

# Step 2: authors of ONE paper, in order
query = """
SELECT a.name, pa.position
FROM paper_authors AS pa
JOIN authors AS a ON a.author_id = pa.author_id
WHERE pa.paper_id = ?
ORDER BY pa.position
"""

some_id = conn.execute("SELECT paper_id FROM papers LIMIT 1").fetchone()[0]   # take the first paper's id
print("\nauthors of", some_id)
for row in conn.execute(query, (some_id,)):
    print(row)

text = conn.execute(
    "SELECT full_text FROM papers WHERE paper_id = ?", ("2203.16487v6",)
).fetchone()[0]
print(text[:2000])  
