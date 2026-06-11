"""Shared pytest fixtures for the QA path.

Provides a `client` you can use in any test to call the API, with the
database reset to seed data before each test.
"""
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Make app_under_test.py importable (it's one folder up).
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app_under_test import app, reset_db  # noqa: E402


@pytest.fixture()
def client():
    reset_db()  # clean slate before each test
    with TestClient(app) as c:
        yield c
