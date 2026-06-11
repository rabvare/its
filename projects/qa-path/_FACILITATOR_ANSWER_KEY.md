# 🔑 Facilitator Answer Key (SPOILERS — don't hand to participants)

There are **3 seeded bugs** in `app_under_test.py`. Each is caught by one of the TODO tests.

| # | Bug | Where | Correct behavior | Caught by |
|---|---|---|---|---|
| 1 | `POST /transactions` returns **200**, not 201 | `create_transaction` (no `status_code=201`) | Return 201 on create | `test_create_returns_201` |
| 2 | `/summary` **net is wrong**: `net = income - expenses` | `summary()` | Expenses are negative, so `net = income + expenses` (= 2320, not 2680) | `test_summary_net_is_correct` |
| 3 | `DELETE` of a **non-existent id returns 200** | `delete_transaction` (never checks if anything was removed) | Return **404** when the id isn't found | `test_delete_missing_returns_404` |

Extra discussion points if participants go deeper:
- `by_category` correctly excludes income (this one is *not* a bug — good to confirm with a test).
- The app accepts any `type` string (no enum validation) — a reasonable "should we validate?" conversation, not a seeded bug.

Teaching beat: the value isn't "find 3 bugs," it's that **a failing test is objective evidence**. Have them paste the failure into Claude and reason about app-vs-test before concluding.
