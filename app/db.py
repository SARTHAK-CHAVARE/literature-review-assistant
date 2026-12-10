import sqlite3

DB_PATH = "literature.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS papers (
    paper_id   TEXT PRIMARY KEY,
    title      TEXT NOT NULL,
    abstract   TEXT,
    published  TEXT,
    pdf_url    TEXT
);

CREATE TABLE IF NOT EXISTS authors (
    author_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS paper_authors(
    paper_id TEXT NOT NULL,
    author_id INTEGER NOT NULL,
    position INTEGER NOT NULL,
    FOREIGN KEY (paper_id) REFERENCES papers (paper_id),
    FOREIGN KEY (author_id) REFERENCES authors (author_id),
    PRIMARY KEY(paper_id,author_id)
);

CREATE TABLE IF NOT EXISTS chunks (
    chunk_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    paper_id     TEXT NOT NULL,
    chunk_index  INTEGER NOT NULL,
    page_no      INTEGER NOT NULL,
    text         TEXT NOT NULL,
    FOREIGN KEY (paper_id) REFERENCES papers (paper_id)
);

CREATE TABLE IF NOT EXISTS jobs (
    job_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    topic       TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'queued'
                CHECK (status IN ('queued', 'running', 'done', 'failed')),
    progress    TEXT,
    error       TEXT,
    result      TEXT,
    created_at  TEXT NOT NULL DEFAULT (datetime('now')),
    finished_at TEXT
);

CREATE TABLE IF NOT EXISTS job_papers (
    job_id   INTEGER NOT NULL,
    paper_id TEXT NOT NULL,
    FOREIGN KEY (job_id) REFERENCES jobs (job_id),
    FOREIGN KEY (paper_id) REFERENCES papers (paper_id),
    PRIMARY KEY (job_id, paper_id)
);

CREATE TABLE IF NOT EXISTS feedback (
    feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id      INTEGER NOT NULL,
    rating      INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment     TEXT,
    created_at  TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (job_id) REFERENCES jobs (job_id)
);
"""

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode=WAL")
    return conn

def create_tables():
    with get_connection() as conn:
        conn.executescript(SCHEMA)


def add_full_text_column():
    with get_connection() as conn:
        columns = [row[1] for row in conn.execute("PRAGMA table_info(papers)")]   # names of current columns
        if "full_text" not in columns:
            conn.execute("ALTER TABLE papers ADD COLUMN full_text TEXT")          # YOUR TURN: the ALTER TABLE statement
            print("added full_text column")
        else:
            print("full_text already exists")

if __name__ == "__main__":
    create_tables()
    add_full_text_column()