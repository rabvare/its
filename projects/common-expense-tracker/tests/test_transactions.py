"""MOVE 2 — use AI to test your own changes.

Run the tests from the `common-expense-tracker/` folder:

    pytest -q

There's one example test below that already passes. After you finish each TODO,
ask AI to write tests for it here and run them. Suggested prompt:

    "Write pytest tests for the /summary endpoint of this FastAPI app, using the
     `client` fixture in tests/conftest.py. Base the expected values on the spec
     in the TODO #3 comment: by_category must contain EXPENSES ONLY (no income).
     Then tell me how to run them."

Watch what the tests catch — especially for /summary. 👀
"""


# ✅ EXAMPLE (already works): listing transactions returns a non-empty list.
def test_list_transactions_ok(client):
    res = client.get("/transactions")
    assert res.status_code == 200
    body = res.json()
    assert isinstance(body, list)
    assert len(body) > 0
    assert {"id", "date", "category", "merchant", "amount", "type"} <= body[0].keys()


# ------------------------------------------------------------------------------
# TODO (Move 2): ask AI to fill these in, then run `pytest`.
# ------------------------------------------------------------------------------

# def test_create_transaction(client):
#     ...  # POST /transactions -> 201, and it shows up in GET /transactions

# def test_delete_transaction(client):
#     ...  # DELETE an id -> {"deleted": id}; deleting a missing id -> 404

# def test_summary_by_category_excludes_income(client):
#     ...  # /summary: "Income" must NOT be a key in by_category, and a category
#          # that also has an income row (Health) must reflect EXPENSES ONLY

# def test_get_missing_transaction_returns_404(client):
#     ...  # MOVE 3 regression test: GET /transactions/999999 must NOT 500
