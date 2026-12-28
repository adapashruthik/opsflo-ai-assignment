import sqlite3
from contextlib import closing
from pathlib import Path

from models import ComplaintRecord

DB_PATH = Path(__file__).parent / "data" / "maintenance.db"


def _connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS maintenance_complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        complaint TEXT NOT NULL,
        category TEXT NOT NULL,
        priority TEXT NOT NULL,
        reason TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP)""")
    return conn


def save(record: ComplaintRecord) -> int:
    with closing(_connect()) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO maintenance_complaints (complaint, category, priority, reason) "
            "VALUES (?, ?, ?, ?)",
            (record.complaint, record.category, record.priority, record.reason))
        return cursor.lastrowid


def fetch_all() -> list[dict]:
    with closing(_connect()) as conn:
        rows = conn.execute("SELECT * FROM maintenance_complaints ORDER BY id")
        return [dict(row) for row in rows]
