"""SQLite helper for PennyPilot.

On startup we create the `transactions` table and seed it from
`data/transactions.csv` if the table is empty. You normally won't need to
change this file — focus on `main.py`.
"""
import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "pennypilot.db"
CSV_PATH = BASE_DIR / "data" / "transactions.csv"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # rows behave like dicts
    return conn


def init_db() -> None:
    """Create the table and seed it from the CSV if empty."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            date      TEXT    NOT NULL,
            category  TEXT    NOT NULL,
            merchant  TEXT    NOT NULL,
            amount    REAL    NOT NULL,
            type      TEXT    NOT NULL
        )
        """
    )
    conn.commit()

    count = conn.execute("SELECT COUNT(*) AS n FROM transactions").fetchone()["n"]
    if count == 0 and CSV_PATH.exists():
        with open(CSV_PATH, newline="") as f:
            reader = csv.DictReader(f)
            rows = [
                (r["date"], r["category"], r["merchant"], float(r["amount"]), r["type"])
                for r in reader
            ]
        conn.executemany(
            "INSERT INTO transactions (date, category, merchant, amount, type) "
            "VALUES (?, ?, ?, ?, ?)",
            rows,
        )
        conn.commit()
    conn.close()
