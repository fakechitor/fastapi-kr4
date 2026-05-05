"""
Shared fixtures for all test modules.

The users in-memory db and ID sequence are reset before every test so that
tests are fully isolated from each other (task 11.2 requirement).
"""
from itertools import count

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.routers import users as users_module


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_users_db():
    """Clear in-memory db and restart ID counter before (and after) each test."""
    users_module.db.clear()
    users_module._id_seq = count(start=1)
    yield
    users_module.db.clear()
    users_module._id_seq = count(start=1)
