"""
Task 10.1 — Custom exception handling.

Tests verify that:
- CustomExceptionA (400) is raised and returns the expected error schema.
- CustomExceptionB (404) is raised when a resource is not found.
- Both handlers return ErrorResponse-compatible JSON bodies.
"""
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_exception_a_is_raised_by_default():
    response = client.get("/errors/a")
    assert response.status_code == 400
    data = response.json()
    assert data["error"] == "CustomExceptionA"
    assert data["status_code"] == 400
    assert "detail" in data


def test_exception_a_not_raised_when_fail_false():
    response = client.get("/errors/a?fail=false")
    assert response.status_code == 200
    assert response.json()["message"] == "No error raised"


def test_exception_b_item_not_found():
    response = client.get("/errors/b/999")
    assert response.status_code == 404
    data = response.json()
    assert data["error"] == "CustomExceptionB"
    assert data["status_code"] == 404
    assert "999" in data["detail"]


def test_exception_b_item_found():
    response = client.get("/errors/b/1")
    assert response.status_code == 200
    data = response.json()
    assert data["item"] == "apple"


def test_exception_b_all_valid_items():
    for item_id, expected in [(1, "apple"), (2, "banana"), (3, "cherry")]:
        response = client.get(f"/errors/b/{item_id}")
        assert response.status_code == 200
        assert response.json()["item"] == expected


def test_error_response_schema_fields():
    """Both custom exceptions must include error, detail, status_code fields."""
    resp_a = client.get("/errors/a").json()
    resp_b = client.get("/errors/b/0").json()
    for data in (resp_a, resp_b):
        assert "error" in data
        assert "detail" in data
        assert "status_code" in data
