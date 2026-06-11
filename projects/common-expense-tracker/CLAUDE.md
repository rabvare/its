# CLAUDE.md — PennyPilot project rules

## About me
- I'm in an intro AI bootcamp and may be new to coding. Explain changes simply, with a one-line "why" when you use a new concept.

## How to work
- For each TODO, **show a short plan first**, then implement after I'm okay with it.
- Make the **smallest change** that completes the TODO. Don't refactor unrelated code.
- After editing, tell me **exactly how to test it** (the URL/endpoint or command).
- If something is ambiguous, **ask me** rather than guessing.

## Project facts (don't get these wrong)
- Stack: **FastAPI + SQLite + Pydantic**, Python 3.11+.
- DB access is plain `sqlite3` via `get_connection()` in `backend/database.py`. Use that helper.
- The table is `transactions(id, date, category, merchant, amount, type)`. **Do not change the schema.**
- `amount` is negative for expenses, positive for income.
- Don't add new dependencies. Don't delete `data/transactions.csv` or the DB.

## Never
- Never invent endpoints, columns, or library functions. If unsure, say so.
- Never make large multi-file rewrites without showing a plan first.
