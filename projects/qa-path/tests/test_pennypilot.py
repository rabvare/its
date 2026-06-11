"""QA path — your test suite (half-baked).

One real test is written for you as an example. The rest are TODOs.
Write them with Claude, run `pytest -v`, and let the failures reveal the bugs.

Run all tests from the qa-path folder:
    pytest -v
"""


# ✅ EXAMPLE (already passing): listing returns the 5 seeded transactions.
def test_list_returns_seed_data(client):
    res = client.get("/transactions")
    assert res.status_code == 200
    assert len(res.json()) == 5


# 🔧 TODO 1: Creating a transaction should return HTTP 201 (Created).
# Prompt idea: "Write a pytest test using the `client` fixture that POSTs a
# valid transaction to /transactions and asserts the status code is 201 and
# the response contains an 'id'."
def test_create_returns_201(client):
    ...  # TODO: implement me


# 🔧 TODO 2: The /summary 'net' should equal income + expenses.
# With the seed data: income = 2500, expenses = -180, so net should be 2320.
# Write the assertion and see what the API actually returns.
def test_summary_net_is_correct(client):
    ...  # TODO: implement me


# 🔧 TODO 3: Deleting a transaction id that doesn't exist should return 404.
# Prompt idea: "Write a test that DELETEs /transactions/99999 (which doesn't
# exist) and asserts the status code is 404."
def test_delete_missing_returns_404(client):
    ...  # TODO: implement me


# 🔧 TODO 4 (your own): pick one more behavior worth checking and test it.
# Ideas: by_category only counts expenses; created item then appears in the list;
# posting an invalid `type` is rejected. Ask Claude to help you choose + write it.
