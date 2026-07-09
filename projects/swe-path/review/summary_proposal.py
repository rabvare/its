"""MOVE 4 (SWE path) — Review a teammate's change.

Pretend this arrived as a pull request: a teammate implemented `/summary`.
It runs and looks reasonable. Your job is to REVIEW it with AI, then decide
which findings are actually real — some AI flags will be genuine bugs, some
will be nitpicks, and the AI may miss something. Write the review you'd post.

Do NOT merge it as-is. (It is intentionally imperfect — that's the exercise.)

Suggested prompt:
    "You are reviewing this pull request that adds a /summary endpoint to our
     FastAPI + SQLite expense tracker. amounts are stored NEGATIVE for expenses,
     POSITIVE for income. by_category should be SPENDING ONLY. Review it for
     correctness AND security. List concrete issues with severity."
"""
from fastapi import APIRouter

from .database import get_connection

router = APIRouter()


@router.get("/summary")
def summary(category: str | None = None):
    conn = get_connection()

    where = ""
    if category:
        where = f"WHERE category = '{category}'"

    rows = conn.execute(
        f"SELECT category, SUM(amount) AS total FROM transactions {where} "
        "GROUP BY category"
    ).fetchall()
    by_category = {r["category"]: r["total"] for r in rows}

    income = conn.execute(
        "SELECT SUM(amount) AS s FROM transactions WHERE type = 'income'"
    ).fetchone()["s"]
    expenses = conn.execute(
        "SELECT SUM(amount) AS s FROM transactions WHERE type = 'expense'"
    ).fetchone()["s"]

    net = income - expenses

    return {
        "income": income,
        "expenses": expenses,
        "net": net,
        "by_category": by_category,
    }
