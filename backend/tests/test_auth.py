
import pytest

from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


@pytest.fixture
def registered_user():
    import uuid

    email = f"{uuid.uuid4().hex}@example.com"

    response = client.post(
        "/api/auth/register",
        json={
            "name": "Тестовый пользователь",
            "email": email,
            "password": "TestPassword123",
            "phone": "+79991234567",
        },
    )

    assert response.status_code == 201

    return {
        "email": email,
        "password": "TestPassword123",
    }


def test_register_user():
    import uuid

    response = client.post(
        "/api/auth/register",
        json={
            "name": "Иван",
            "email": f"{uuid.uuid4().hex}@example.com",
            "password": "Password123",
            "phone": "+79990000000",
        },
    )

    assert response.status_code == 201
    assert "access_token" in response.json()


def test_login_user(registered_user):
    response = client.post(
        "/api/auth/login",
        json=registered_user,
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(registered_user):
    response = client.post(
        "/api/auth/login",
        json={
            "email": registered_user["email"],
            "password": "WrongPassword123",
        },
    )

    assert response.status_code == 401


def test_protected_route_without_token():
    response = client.get("/api/auth/me")

    assert response.status_code == 401


def test_protected_route_with_token(registered_user):
    login_response = client.post(
        "/api/auth/login",
        json=registered_user,
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert response.json()["email"] == registered_user["email"]


def test_invalid_token():
    response = client.get(
        "/api/auth/me",
        headers={
            "Authorization": "Bearer invalid_token"
        },
    )

    assert response.status_code == 401

