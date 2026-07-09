# 🧑‍💻 SWE Path — Build features on PennyPilot

You've got the shared app running. Now play **software engineer**: add real features with AI as your pair.
You'll work **inside the common project** (`../common-expense-tracker`) — that's your codebase.

> The whole point: practice the loop **scope with Plan mode → implement with Claude → review the diff → run → verify**, on features slightly bigger than the Day 2 TODOs.

## Setup
Make sure the common app runs (see its README). You'll edit files in `common-expense-tracker/backend/`.
Keep its `CLAUDE.md` — it already tells Claude the project's rules.

---

## Your features (half-baked specs — you fill in the code with AI)

### Feature A — Budgets per category
Let users set a monthly budget for a category and see how they're tracking against it.
- New table `budgets(category TEXT PRIMARY KEY, monthly_limit REAL)`.
- `POST /budgets` — set/replace a budget `{ "category": "Groceries", "monthly_limit": 600 }`.
- `GET /budgets` — list all budgets.
- `GET /budgets/status` — for each budgeted category, return `{category, limit, spent_this_month, remaining}`.

> A starter stub is provided in `starter_budgets.py` — copy it into `backend/`, then finish the TODOs with Claude and wire the routes into `main.py`.

### Feature B — Monthly summary
- `GET /summary/monthly` — totals grouped by `YYYY-MM`: income, expenses, net per month.
- Hint: in SQLite, `substr(date, 1, 7)` gives `YYYY-MM`.

### Feature C — Input validation (make it robust)
- Reject `type` that isn't `"expense"` or `"income"` (HTTP 422 with a clear message).
- Reject empty `category`/`merchant`.
- Do it with Pydantic validators in `models.py`.

### Move 4 — Review a teammate's change (AI as reviewer)
A teammate opened a PR adding a `/summary` endpoint: `review/summary_proposal.py`.
It runs and looks reasonable — **don't merge it as-is.**
- Use AI to **review it** for correctness *and* security: *"Review this PR. amounts
  are negative for expenses, positive for income; by_category should be spending
  only. List concrete issues with severity."*
- Then use **your judgment**: some AI findings are real bugs, some are nitpicks —
  and it might miss one. Decide what actually blocks the PR and write the review.
- The lesson: AI is a strong *first-pass* reviewer, but you own the call.

---

## How to drive it (starter prompts)

**Scope first (Plan mode, Opus 4.8 is a good choice here):**
> Read backend/main.py, models.py, database.py. I want to add "Budgets per category" (paste the spec). Give me a step-by-step plan: what files change, what the new table and endpoints look like. Don't write code yet.

**Then implement (Sonnet 4.6):**
> Implement step 1 of the plan: add a `budgets` table in database.py and a `Budget` model in models.py. Show the diff and tell me how to test it.

**Verify like an engineer:**
- Run the server, exercise each endpoint in `/docs`.
- Try a bad request on purpose — does validation behave?
- Ask Claude: *"What edge cases am I missing for budgets/status?"*

## Definition of done
- All three features work in `/docs`.
- You can explain, out loud, **what you built, where the AI was wrong, and how you caught it.** (That's your interview story.)

## Stretch
- Add `DELETE /budgets/{category}`.
- Add a tiny "Budgets" section to `frontend/index.html`.
- Ask Claude to write a couple of pytest tests for your new endpoints (then hand off to a QA-path friend!).
