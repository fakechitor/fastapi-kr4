"""
Task 11.1 — Synchronous unit tests for the in-memory users CRUD API.

Uses pytest + fastapi.testclient.TestClient.
State is reset between tests by the autouse fixture in conftest.py.
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ---------- Individual test functions ----------

def test_create_user_returns_201():
    response = client.post("/users", json={"username": "alice", "age": 30})
    assert response.status_code == 201


def test_create_user_response_structure():
    response = client.post("/users", json={"username": "alice", "age": 30})
    data = response.json()
    assert set(data.keys()) == {"id", "username", "age"}
    assert data["username"] == "alice"
    assert data["age"] == 30
    assert isinstance(data["id"], int)


def test_get_existing_user_returns_200():
    user_id = client.post("/users", json={"username": "bob", "age": 25}).json()["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200


def test_get_existing_user_returns_correct_data():
    created = client.post("/users", json={"username": "bob", "age": 25}).json()
    response = client.get(f"/users/{created['id']}")
    data = response.json()
    assert data["id"] == created["id"]
    assert data["username"] == "bob"
    assert data["age"] == 25


def test_get_nonexistent_user_returns_404():
    response = client.get("/users/9999")
    assert response.status_code == 404


def test_delete_existing_user_returns_204():
    user_id = client.post("/users", json={"username": "charlie", "age": 35}).json()["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204


def test_delete_nonexistent_user_returns_404():
    response = client.delete("/users/9999")
    assert response.status_code == 404


def test_deleted_user_is_no_longer_accessible():
    user_id = client.post("/users", json={"username": "dave", "age": 40}).json()["id"]
    client.delete(f"/users/{user_id}")
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 404


# ---------- Grouped test class ----------

class TestUserCRUD:
    def test_multiple_users_get_unique_ids(self):
        id1 = client.post("/users", json={"username": "u1", "age": 21}).json()["id"]
        id2 = client.post("/users", json={"username": "u2", "age": 22}).json()["id"]
        assert id1 != id2

    def test_create_preserves_all_fields(self):
        payload = {"username": "structured_user", "age": 28}
        data = client.post("/users", json=payload).json()
        assert data["username"] == payload["username"]
        assert data["age"] == payload["age"]

    def test_double_delete_second_returns_404(self):
        user_id = client.post("/users", json={"username": "temp", "age": 20}).json()["id"]
        client.delete(f"/users/{user_id}")
        response = client.delete(f"/users/{user_id}")
        assert response.status_code == 404
