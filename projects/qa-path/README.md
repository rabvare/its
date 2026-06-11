# 🐛 QA Path — Test PennyPilot & hunt the seeded bugs

Play **QA engineer**: this is a "release candidate" build of PennyPilot that *looks* finished —
but it shipped with a few **intentional bugs**. Your job: write tests with AI, run them, and let
the failures expose the defects. Then write up what you found.

> This is the real QA-with-AI loop: **turn requirements into tests → run → a failing test is a found bug → triage & report.**

## Setup
From inside this folder (`qa-path`):
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```
You should see **1 test pass** (the example) and several TODO tests that do nothing yet.

Want to poke the app by hand first?
```bash
python3 -m uvicorn app_under_test:app --reload   # then open /docs
```

## The spec (what *should* be true)
1. `GET /transactions` returns all transactions. ✅ (already covered)
2. `POST /transactions` creates a transaction and returns **HTTP 201** with an `id`.
3. `GET /summary` returns `income`, `expenses`, `net`, and a per-category breakdown.
   With the seed data: `income = 2500`, `expenses = -180`, so **`net` should be `2320`**.
4. `DELETE /transactions/{id}` removes a transaction; deleting an **id that doesn't exist returns HTTP 404**.

## Your job
1. Open `tests/test_pennypilot.py`. Finish **TODO 1–4** with Claude (use the starter prompts in the comments).
2. Run `pytest -v`. **A failing test means you found a bug.** 🎯
3. For each bug, write a one-line report in `BUG_REPORT.md` (create it):
   > *Endpoint · what you expected · what actually happened · the failing test name.*
4. Bonus: ask Claude to suggest **edge cases you haven't tested** and add one.

## How to drive it (starter prompts)
**Write a test:**
> Using pytest and the `client` fixture in conftest.py, write `test_create_returns_201`: POST a valid transaction to `/transactions` and assert the status is 201 and the body has an `id`. Just the test function.

**Investigate a failure:**
> This test failed: \<paste output\>. The app code is in app_under_test.py: \<paste the relevant endpoint\>. Explain *why* it fails and whether the bug is in the app or my test. Don't fix the app yet — I'm doing QA, I just want to confirm the defect.

> ⚠️ You're testing, not fixing. Resist the urge to "fix" the app — your deliverable is **tests + a bug report.** (Handing the bug back to a SWE-path teammate to fix is a great cross-path exercise.)

## Definition of done
- TODO tests 1–4 implemented; `pytest -v` run.
- A `BUG_REPORT.md` listing each defect you found, backed by a failing test.
- You can explain how AI helped you write tests faster — and where you had to check its work.

## Files
```
app_under_test.py          ← the buggy app you're testing (don't edit it)
tests/
  conftest.py              ← the `client` fixture (done for you)
  test_pennypilot.py       ← finish the TODO tests here
requirements.txt
CLAUDE.md
```
