"""
Task 11.2 — Asynchronous unit tests for the in-memory users CRUD API.

Uses:
- pytest-asyncio (asyncio_mode = auto, set in pytest.ini)
- httpx.AsyncClient + ASGITransport (no real server needed)
- Faker for realistic test data generation
- State isolation via the autouse fixture in conftest.py
"""
import pytest
import pytest_asyncio
from faker import Faker
from httpx import ASGITransport, AsyncClient

from app.main import app

faker = Faker()


@pytest_asyncio.fixture
async def ac() -> AsyncClient:
    """Async HTTP client wired directly to the ASGI app — no Uvicorn needed."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client


def _user_payload() -> dict:
    return {"username": faker.user_name(), "age": faker.random_int(min=19, max=80)}


# ---------- Individual async test functions ----------

async def test_create_user_201(ac: AsyncClient):
    payload = _user_payload()
    response = await ac.post("/users", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == payload["username"]
    assert data["age"] == payload["age"]
    assert "id" in data


async def test_get_existing_user_200(ac: AsyncClient):
    payload = _user_payload()
    created = (await ac.post("/users", json=payload)).json()

    response = await ac.get(f"/users/{created['id']}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == created["id"]
    assert data["username"] == payload["username"]
    assert data["age"] == payload["age"]


async def test_get_nonexistent_user_404(ac: AsyncClient):
    response = await ac.get("/users/99999")
    assert response.status_code == 404


async def test_delete_existing_user_204(ac: AsyncClient):
    user_id = (await ac.post("/users", json=_user_payload())).json()["id"]
    response = await ac.delete(f"/users/{user_id}")
    assert response.status_code == 204


async def test_delete_nonexistent_user_404(ac: AsyncClient):
    response = await ac.delete("/users/99999")
    assert response.status_code == 404


async def test_double_delete_second_returns_404(ac: AsyncClient):
    user_id = (await ac.post("/users", json=_user_payload())).json()["id"]
    await ac.delete(f"/users/{user_id}")
    response = await ac.delete(f"/users/{user_id}")
    assert response.status_code == 404


# ---------- Grouped async test class ----------

class TestAsyncUserCRUD:
    async def test_create_and_retrieve(self, ac: AsyncClient):
        payload = _user_payload()
        user_id = (await ac.post("/users", json=payload)).json()["id"]

        get_resp = await ac.get(f"/users/{user_id}")
        assert get_resp.status_code == 200
        assert get_resp.json()["id"] == user_id

    async def test_create_delete_then_get_is_404(self, ac: AsyncClient):
        user_id = (await ac.post("/users", json=_user_payload())).json()["id"]
        await ac.delete(f"/users/{user_id}")

        get_resp = await ac.get(f"/users/{user_id}")
        assert get_resp.status_code == 404

    async def test_faker_generates_varied_data(self, ac: AsyncClient):
        """Multiple Faker-generated users should receive unique IDs."""
        ids = set()
        for _ in range(5):
            resp = await ac.post("/users", json=_user_payload())
            assert resp.status_code == 201
            ids.add(resp.json()["id"])
        assert len(ids) == 5
