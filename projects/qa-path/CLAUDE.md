# CLAUDE.md — QA path rules

## My role
- I'm doing **QA**, not development. Help me write **tests** and investigate failures.
- Do **not** edit `app_under_test.py` to "fix" bugs unless I explicitly ask. Finding and reporting defects is the goal.

## How to help
- Write small, focused **pytest** tests using the `client` fixture from `tests/conftest.py`.
- One behavior per test; clear names; clear assertions.
- When a test fails, help me decide: **is the bug in the app or in my test?** Explain your reasoning.
- Suggest edge cases I might have missed.

## Facts
- App is FastAPI; tests use `fastapi.testclient.TestClient` (provided via the `client` fixture).
- `reset_db()` runs before each test, so seed data is: income 2500 total, expenses -180 total.
- Expenses are stored as **negative** amounts.

## Never
- Never invent endpoints or fields that aren't in `app_under_test.py`.
- Never weaken a test just to make it pass.
