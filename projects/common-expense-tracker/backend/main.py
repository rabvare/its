"""PennyPilot API — a tiny personal expense tracker.

This project is HALF-BAKED on purpose. Some endpoints work; others are
marked `# TODO` for you to finish with Claude. Run it with:

    python3 -m uvicorn backend.main:app --reload

Then open http://127.0.0.1:8000/docs to try the API, or
http://127.0.0.1:8000/ for the little web UI.
"""
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from .database import get_connection, init_db
from .models import Transaction, TransactionIn


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create + seed the database when the app starts up."""
    init_db()
    yield


app = FastAPI(
    title="PennyPilot",
    description="A tiny expense tracker for the AI bootcamp.",
    lifespan=lifespan,
)

FRONTEND = Path(__file__).resolve().parent.parent / "frontend" / "index.html"


@app.get("/")
def home() -> FileResponse:
    """Serve the minimal web UI."""
    return FileResponse(FRONTEND)


# ---------------------------------------------------------------------------
# ✅ WORKING: list all transactions
# ---------------------------------------------------------------------------
@app.get("/transactions", response_model=list[Transaction])
def list_transactions() -> list[dict]:
    """Return every transaction, newest first."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, date, category, merchant, amount, type "
        "FROM transactions ORDER BY date DESC, id DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


# ---------------------------------------------------------------------------
# 🔧 TODO #1: create a transaction
# Goal: insert the posted transaction into the database and return it
#       (including its new `id`) with HTTP 201.
# Hints:
#   - Use `get_connection()`.
#   - INSERT INTO transactions (date, category, merchant, amount, type)
#       VALUES (?, ?, ?, ?, ?)
#   - `cursor.lastrowid` gives you the new id.
# Try this prompt in Antigravity (Plan mode first):
#   "Implement create_transaction in backend/main.py. Insert the TransactionIn
#    fields into the transactions table, return the created Transaction with its
#    new id and status code 201. Show me a plan, then the code. Don't change the
#    schema."
# ---------------------------------------------------------------------------
@app.post("/transactions", response_model=Transaction, status_code=201)
def create_transaction(tx: TransactionIn) -> dict:
    raise HTTPException(status_code=501, detail="TODO #1: not implemented yet")


# ---------------------------------------------------------------------------
# 🔧 TODO #2: delete a transaction by id
# Goal: delete the row with the given id. Return 404 if it doesn't exist,
#       otherwise return {"deleted": id}.
# Hint: check `cursor.rowcount` after the DELETE to know if anything was removed.
# ---------------------------------------------------------------------------
@app.delete("/transactions/{tx_id}")
def delete_transaction(tx_id: int) -> dict:
    raise HTTPException(status_code=501, detail="TODO #2: not implemented yet")


# ---------------------------------------------------------------------------
# 🔧 TODO #3: spending summary
# Goal: return total income, total expenses, net balance, and a breakdown of
#       total spend per category. Example shape:
#   {
#     "income": 4900.0,
#     "expenses": -2310.5,
#     "net": 2589.5,
#     "by_category": {"Groceries": -540.2, "Dining": -180.0, ...}
#   }
# Hint: a `GROUP BY category` query makes the breakdown easy.
# ---------------------------------------------------------------------------
@app.get("/summary")
def summary() -> dict:
    raise HTTPException(status_code=501, detail="TODO #3: not implemented yet")
