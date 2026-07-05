# 💸 PennyPilot — the shared bootcamp project (half-baked)

A tiny **personal expense tracker**: FastAPI + SQLite + a minimal web UI.
We build this **together on Day 2** and finish the core at the **start of Day 3**.
Some of it works; the interesting parts are left as `# TODO` for you to finish **with Claude**.

This is your training ground for the AI workflow: *Plan → prompt → review the diff → run → verify.*

---

## Run it

From inside this folder (`common-expense-tracker`):

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
python3 -m uvicorn backend.main:app --reload
```

- Web UI: http://127.0.0.1:8000/
- Interactive API docs: http://127.0.0.1:8000/docs
- The database (`pennypilot.db`) is created and seeded from `data/transactions.csv` automatically on first run.

> If you ever want a fresh start, stop the server, delete `pennypilot.db`, and run again.

---

## What works vs. what's TODO

| Endpoint | Status |
|---|---|
| `GET /transactions` | ✅ works — lists all transactions |
| `GET /` (web UI) | ✅ works |
| `POST /transactions` | 🔧 **TODO #1** — create a transaction |
| `DELETE /transactions/{id}` | 🔧 **TODO #2** — delete a transaction |
| `GET /summary` | 🔧 **TODO #3** — income/expense/net + per-category breakdown |

Each TODO in `backend/main.py` has a goal, hints, and a starter prompt.

---

## How to work through a TODO (the loop we teach)

1. **Open `backend/main.py`** and read the TODO you're tackling.
2. **Open Antigravity chat, select Claude (Sonnet 4.6).** Turn on **Plan mode** for non-trivial changes.
3. **Paste the starter prompt** from the TODO comment. Ask for a *plan first*.
4. **Read the plan**, then let it write the code. **Review the diff** before accepting.
5. **Run the server** and test in `/docs` (or the web UI).
6. If it's wrong, tell Claude *specifically* what's wrong and iterate.

### Suggested order
TODO #1 (create) → check the "Add a transaction" form works in the UI →
TODO #3 (summary) → TODO #2 (delete).

---

## Stretch goals (if you finish early)
- Add a `GET /transactions?category=Groceries` filter.
- Add basic validation: reject `type` values other than `expense`/`income`.
- Show the `/summary` numbers at the top of the web UI.

> For every stretch goal, practice asking Claude for a **plan first**, then implement.

## Files
```
backend/
  main.py          ← the API + the TODOs you'll finish
  models.py        ← data shapes (Pydantic)
  database.py      ← SQLite setup + seeding (you won't usually touch this)
  requirements.txt
frontend/
  index.html       ← minimal web UI (calls the API)
data/
  transactions.csv ← seed data
CLAUDE.md          ← rules Claude follows in this project
```
