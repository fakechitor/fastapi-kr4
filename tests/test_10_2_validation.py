"""
Task 10.2 — Request data validation with custom error handling.

Tests verify that:
- Valid User payloads are accepted (200).
- Invalid payloads return 422 with a custom JSON body (not FastAPI's default).
- Each constrained field (age, email, password length) is validated correctly.
- The optional 'phone' field defaults to 'Unknown'.
"""
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

VALID_USER = {
    "username": "john_doe",
    "age": 25,
    "email": "john@example.com",
    "password": "securepass",
    "phone": "+7-900-000-0000",
}


def test_valid_user_accepted():
    response = client.post("/validate/user", json=VALID_USER)
    assert response.status_code == 200
    assert response.json()["message"] == "User is valid"


def test_valid_user_returns_user_data():
    response = client.post("/validate/user", json=VALID_USER)
    user = response.json()["user"]
    assert user["username"] == VALID_USER["username"]
    assert user["age"] == VALID_USER["age"]
    assert user["email"] == VALID_USER["email"]


def test_phone_defaults_to_unknown():
    payload = {k: v for k, v in VALID_USER.items() if k != "phone"}
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 200
    assert response.json()["user"]["phone"] == "Unknown"


def test_age_must_be_greater_than_18():
    payload = {**VALID_USER, "age": 18}  # conint(gt=18) rejects 18
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 422
    data = response.json()
    assert data["error"] == "Validation failed"


def test_age_below_18_rejected():
    payload = {**VALID_USER, "age": 15}
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 422


def test_invalid_email_rejected():
    payload = {**VALID_USER, "email": "not-an-email"}
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 422
    data = response.json()
    assert data["error"] == "Validation failed"


def test_password_too_short_rejected():
    payload = {**VALID_USER, "password": "short"}  # < 8 chars
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 422


def test_password_too_long_rejected():
    payload = {**VALID_USER, "password": "x" * 17}  # > 16 chars
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 422


def test_password_boundary_min_valid():
    payload = {**VALID_USER, "password": "x" * 8}  # exactly 8 — valid
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 200


def test_password_boundary_max_valid():
    payload = {**VALID_USER, "password": "x" * 16}  # exactly 16 — valid
    response = client.post("/validate/user", json=payload)
    assert response.status_code == 200


def test_custom_error_body_structure():
    """Custom handler must return {error, details} — not FastAPI's default {detail}."""
    payload = {**VALID_USER, "age": 10}
    response = client.post("/validate/user", json=payload)
    data = response.json()
    assert "error" in data
    assert "details" in data
    assert isinstance(data["details"], list)
