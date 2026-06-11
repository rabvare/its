"""PennyPilot — "release candidate" build for the QA path.

This is a self-contained, FULLY-implemented version of the expense tracker
(no FastAPI TODOs left). It looks done... but it ships with a few INTENTIONAL
bugs for you to find by writing tests. See README.md.

Run it directly if you want to poke around:
    python3 -m uvicorn app_under_test:app --reload
Then open http://127.0.0.1:8000/docs
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# In-memory store so the app is deterministic for testing.
SEED = [
    {"id": 1, "date": "2026-05-01", "category": "Income", "merchant": "Payroll", "amount": 2000.0, "type": "income"},
    {"id": 2, "date": "2026-05-02", "category": "Groceries", "merchant": "Migros", "amount": -100.0, "type": "expense"},
    {"id": 3, "date": "2026-05-03", "category": "Dining", "merchant": "Cafe", "amount": -50.0, "type": "expense"},
    {"id": 4, "date": "2026-05-04", "category": "Transport", "merchant": "Uber", "amount": -30.0, "type": "expense"},
    {"id": 5, "date": "2026-05-15", "category": "Income", "merchant": "Freelance", "amount": 500.0, "type": "income"},
]

_db: list[dict] = []
_next_id = 1


def reset_db() -> None:
    """Reset to seed data. Tests can call this for a clean slate."""
    global _db, _next_id
    _db = [dict(row) for row in SEED]
    _next_id = max(r["id"] for r in _db) + 1


@asynccontextmanager
async def lifespan(app: FastAPI):
    reset_db()
    yield


app = FastAPI(title="PennyPilot (QA build)", lifespan=lifespan)


class TransactionIn(BaseModel):
    date: str
    category: str
    merchant: str
    amount: float
    type: str = Field(..., examples=["expense"])


@app.get("/transactions")
def list_transactions() -> list[dict]:
    return sorted(_db, key=lambda r: (r["date"], r["id"]), reverse=True)


@app.post("/transactions")
def create_transaction(tx: TransactionIn):
    global _next_id
    row = tx.model_dump()
    row["id"] = _next_id
    _next_id += 1
    _db.append(row)
    # NOTE: a freshly created resource should return HTTP 201.
    return row


@app.delete("/transactions/{tx_id}")
def delete_transaction(tx_id: int) -> dict:
    global _db
    before = len(_db)
    _db = [r for r in _db if r["id"] != tx_id]
    # NOTE: think about what should happen when tx_id doesn't exist.
    return {"deleted": tx_id, "removed": before - len(_db)}


@app.get("/summary")
def summary() -> dict:
    income = sum(r["amount"] for r in _db if r["type"] == "income")
    expenses = sum(r["amount"] for r in _db if r["type"] == "expense")
    # NOTE: expenses are stored as negative numbers. Double-check this math.
    net = income - expenses
    by_category: dict[str, float] = {}
    for r in _db:
        if r["type"] == "expense":
            by_category[r["category"]] = by_category.get(r["category"], 0.0) + r["amount"]
    return {"income": income, "expenses": expenses, "net": net, "by_category": by_category}
