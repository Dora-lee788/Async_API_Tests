import pytest

API_URL = "/api"


# Позитивные сценарии
@pytest.mark.asyncio
async def test_register_success(client):
    data = {
        "username": "testuser",
        "password": "testpass",
        "email": "testuser@example.com",
        "name": "Test User",
    }
    response = await client.post(API_URL + "/register", json=data)

    assert response.status_code == 201
    assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_login_success(client, registered_user):
    data = {"username": "testuser", "password": "testpass"}
    response = await client.post(API_URL + "/login", json=data)

    assert response.status_code == 200
    assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_get_profile_success(client, registered_user):
    response = await client.get(
        API_URL + "/profile",
        headers={"Authorization": f"Bearer {registered_user}"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "username": "testuser",
        "email": "testuser@example.com",
        "name": "Test User",
    }


@pytest.mark.asyncio
async def test_update_profile_success(client, registered_user):
    data = {"email": "testuser2@example.com", "name": "Test User 2"}
    response = await client.put(
        API_URL + "/profile",
        headers={"Authorization": f"Bearer {registered_user}"},
        json=data,
    )

    assert response.status_code == 200
    assert response.json() == {
        "username": "testuser",
        "email": "testuser2@example.com",
        "name": "Test User 2",
    }


@pytest.mark.asyncio
async def test_register_second_user(client, registered_user):
    data = {
        "username": "seconduser",
        "password": "secondpass",
        "email": "second@example.com",
        "name": "Second User",
    }
    response = await client.post(API_URL + "/register", json=data)

    assert response.status_code == 201
    assert "access_token" in response.json()


# Негативные сценарии
@pytest.mark.asyncio
async def test_duplicate_registration_rejected(client):
    data = {
        "username": "testuser",
        "password": "testpass",
        "email": "testuser@example.com",
        "name": "Test User",
    }
    first_response = await client.post(API_URL + "/register", json=data)
    second_response = await client.post(API_URL + "/register", json=data)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


@pytest.mark.asyncio
async def test_invalid_email_rejected(client):
    data = {
        "username": "badmail",
        "password": "testpass",
        "email": "not-an-email",
        "name": "Bad Email",
    }
    response = await client.post(API_URL + "/register", json=data)

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_wrong_password_rejected(client, registered_user):
    data = {"username": "testuser", "password": "wrongpass"}
    response = await client.post(API_URL + "/login", json=data)

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_unknown_user_rejected(client):
    data = {"username": "unknownuser", "password": "testpass"}
    response = await client.post(API_URL + "/login", json=data)

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_profile_without_token_rejected(client, registered_user):
    response = await client.get(API_URL + "/profile")

    assert response.status_code == 401
