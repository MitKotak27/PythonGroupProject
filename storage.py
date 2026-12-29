import sqlite3
from contextlib import closing
from datetime import datetime, timezone

DB_PATH = "complaints.db"


def init_db(path=DB_PATH):
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS routed_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT,
                text TEXT,
                department TEXT,
                score REAL,
                status TEXT
            )
        """)


def save_results(results, path=DB_PATH):
    init_db(path)
    now = datetime.now(timezone.utc).isoformat()
    rows = [(now, r["text"], r["department"], r["score"], r["status"]) for r in results]
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.executemany(
            "INSERT INTO routed_complaints (created_at, text, department, score, status) "
            "VALUES (?, ?, ?, ?, ?)",
            rows,
        )


def recent(limit=50, path=DB_PATH):
    init_db(path)
    with closing(sqlite3.connect(path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM routed_complaints ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [dict(r) for r in rows]
