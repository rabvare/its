# 💸 PennyPilot — the shared bootcamp project (half-baked)

A tiny **personal expense tracker**: FastAPI + SQLite + a minimal web UI.
We build and explore this **together on Day 2**. Some of it works; the interesting
parts are left for you to finish **with AI**.

This project is a playground for **five different ways of working with AI** — not
just "write code for me." You'll practice the loop *Plan → prompt → review the
diff → run → verify* under a few different kinds of pressure.

---

## The five AI "moves" (a day in a new codebase)

| Move | What you practice | Where |
|---|---|---|
| **0 · Understand the codebase** | Get AI to orient you in a repo you've never seen | ↓ below |
| **1 · Build a feature** | Implement a TODO with Plan mode | `backend/main.py` |
| **2 · Test your own change** | Have AI write & run `pytest` tests for what you built | `tests/` |
| **3 · Debug from a log** | Find a real bug buried in a huge, noisy log | `logs/pennypilot.log` |
| **4 · Review a change** *(SWE path)* | Review a teammate's PR with AI + your judgment | `../swe-path/review/` |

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

> Fresh start any time: stop the server, delete `pennypilot.db`, run again.

---

## Move 0 — Understand the codebase (do this FIRST)

You just "joined the team." Before changing anything, use AI to get your bearings.
Open AI chat, point it at this folder, and try prompts like:

- *"Summarize this project and its tech stack in a few sentences."*
- *"Trace what happens when I submit the 'Add a transaction' form — across all the files."*
- *"Draw the call flow as a Mermaid diagram."*
- *"List the API endpoints and tell me which ones aren't implemented yet."*

> ⚠️ **Verify what it tells you against the real files.** AI can describe code
> that isn't there. Skim `main.py` / `database.py` to confirm its summary.

---

## Move 1 + Move 2 — Build each TODO, then test it with AI

There are three `# TODO`s in `backend/main.py`. For **each one**: build it (Move 1),
then immediately have AI **write and run a test** for it (Move 2).

| Endpoint | Status |
|---|---|
| `GET /transactions` | ✅ works — lists all transactions |
| `GET /transactions/{id}` | ⚠️ shipped, but **flaky** — that's Move 3 |
| `GET /` (web UI) | ✅ works |
| `POST /transactions` | 🔧 **TODO #1** — create a transaction |
| `DELETE /transactions/{id}` | 🔧 **TODO #2** — delete a transaction |
| `GET /summary` | 🔧 **TODO #3** — income/expense/net + per-category breakdown |

**The build loop:**
1. Read the TODO in `backend/main.py`.
2. Open AI chat (Claude — Sonnet 4.6), turn on **Plan mode** for non-trivial changes.
3. Paste the starter prompt, ask for a *plan first*, then let it write the code — **review the diff**.
4. Run the server and test in `/docs` or the web UI.
5. Wrong? Tell AI *specifically* what's wrong and iterate.

**Then test it (Move 2):**
```bash
pytest -q          # run from the common-expense-tracker/ folder
```
Ask AI: *"Write pytest tests for the endpoint I just built, using the `client`
fixture in tests/conftest.py, then tell me how to run them."*
👀 Pay attention on **TODO #3 (`/summary`)** — a good test tends to catch
something there.

Suggested order: **TODO #1 (create)** → check the Add form in the UI →
**TODO #3 (summary)** → **TODO #2 (delete)**.

---

## Move 3 — Debug from a log

Users report that `GET /transactions/{id}` **sometimes returns a 500**. You've
got a production log: `logs/pennypilot.log` (~680 lines).

1. **Try it by hand first:** open the log and give yourself **60 seconds** to find
   the bug. (It's rough — that's the point.)
2. **Now use AI:** paste the log in and ask —
   *"Here's our server log. Find the error, explain the root cause, and tell me
   the file and line."*
3. **Reproduce** it: hit `http://127.0.0.1:8000/transactions/999999` → 500.
4. **Fix** it (return a 404 when nothing matches), re-hit the URL to confirm,
   and add a **regression test** (`GET /transactions/999999` → 404).

> Not every scary red line is *the* bug — the log has a few harmless warnings and
> a couple of errors that aren't your problem. Correlate the error with the
> reported symptom.

---

## Move 4 — Review a teammate's change *(SWE path)*

Continue on the **SWE path** (`../swe-path/`): review a teammate's proposed
`/summary` implementation with AI, then decide which findings are real.

---

## Files
```
backend/
  main.py          ← the API + the TODOs you'll finish (+ the flaky endpoint for Move 3)
  models.py        ← data shapes (Pydantic)
  database.py      ← SQLite setup + seeding (you won't usually touch this)
  requirements.txt
frontend/
  index.html       ← minimal web UI (calls the API)
data/
  transactions.csv ← seed data
tests/             ← Move 2: conftest.py + test_transactions.py (write yours here)
logs/
  pennypilot.log   ← Move 3: a big, noisy log with one real bug in it
CLAUDE.md          ← rules Claude follows in this project
```
