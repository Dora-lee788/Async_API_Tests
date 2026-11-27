import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app, users, tokens


@pytest.fixture(autouse=True)
def clear_data():
    users.clear()
    tokens.clear()
    yield
    users.clear()
    tokens.clear()


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as async_client:
        yield async_client


@pytest.fixture
async def registered_user(client):
    response = await client.post(
        "/api/register",
        json={
            "username": "testuser",
            "password": "testpass",
            "email": "testuser@example.com",
            "name": "Test User",
        },
    )
    return response.json()["access_token"]
