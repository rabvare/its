"""Shared test fixtures for PennyPilot.

The `client` fixture gives you a FastAPI TestClient wired to a FRESH, temporary
database that is seeded from data/transactions.csv — so your tests never touch
(or wreck) your real pennypilot.db. Each test that asks for `client` gets a
clean database.

You normally don't need to change this file. In your tests, just do:

    def test_something(client):
        res = client.get("/transactions")
        assert res.status_code == 200
"""
import pytest
from fastapi.testclient import TestClient

from backend import database
from backend.main import app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    # Point the app at a throwaway DB file for this test only.
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    # TestClient runs the app's startup (lifespan), which creates + seeds the DB.
    with TestClient(app) as c:
        yield c
