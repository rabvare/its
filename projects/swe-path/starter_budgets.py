"""Feature A starter — Budgets per category.

HALF-BAKED: copy this file into `common-expense-tracker/backend/` as
`budgets.py`, finish the TODOs with Claude, then import and register the
router in `main.py`:

    from .budgets import router as budgets_router
    app.include_router(budgets_router)

Everything here uses the same `get_connection()` helper as the rest of the app.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from .database import get_connection  # works once this file lives in backend/

router = APIRouter(prefix="/budgets", tags=["budgets"])


class Budget(BaseModel):
    category: str = Field(..., examples=["Groceries"])
    monthly_limit: float = Field(..., gt=0, examples=[600.0])


def ensure_budgets_table() -> None:
    """Create the budgets table if it doesn't exist."""
    conn = get_connection()
    # TODO: CREATE TABLE IF NOT EXISTS budgets (category TEXT PRIMARY KEY, monthly_limit REAL NOT NULL)
    # Hint: conn.execute(...); conn.commit(); conn.close()
    raise NotImplementedError("TODO: create the budgets table")


@router.post("", status_code=201)
def set_budget(budget: Budget) -> dict:
    """Insert or replace a budget for a category."""
    # TODO: INSERT OR REPLACE INTO budgets (category, monthly_limit) VALUES (?, ?)
    raise NotImplementedError("TODO: upsert the budget and return it")


@router.get("")
def list_budgets() -> list[dict]:
    """Return all budgets."""
    # TODO: SELECT category, monthly_limit FROM budgets
    raise NotImplementedError("TODO: return all budgets as a list of dicts")


@router.get("/status")
def budget_status() -> list[dict]:
    """For each budgeted category, compare the limit to this month's spend.

    Return items like:
        {"category": "Groceries", "limit": 600.0,
         "spent_this_month": 412.30, "remaining": 187.70}
    Hint: "this month" = the latest YYYY-MM present in transactions, or just
    use the current month. `substr(date, 1, 7)` gives 'YYYY-MM'. Spending is
    stored as negative amounts, so spent = -SUM(amount) for expenses.
    """
    raise NotImplementedError("TODO: join budgets with monthly spend per category")
