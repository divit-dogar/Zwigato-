from fastapi.testclient import TestClient


REGISTER_URL = "/api/v1/auth/register"
LOGIN_URL = "/api/v1/auth/login"
ME_URL = "/api/v1/auth/me"


def test_register_customer(
    client: TestClient,
) -> None:
    payload = {
        "full_name": "Test Customer",
        "email": "customer@example.com",
        "phone": "9999999999",
        "password": "StrongPassword@123",
    }

    response = client.post(
        REGISTER_URL,
        json=payload,
    )

    assert response.status_code == 201

    body = response.json()

    assert body["full_name"] == payload["full_name"]
    assert body["email"] == payload["email"]
    assert body["phone"] == payload["phone"]
    
    assert "password" not in body


def test_duplicate_email_registration_fails(
    client: TestClient,
) -> None:
    payload = {
        "full_name": "Test Customer",
        "email": "duplicate@example.com",
        "phone": "8888888888",
        "password": "StrongPassword@123",
    }

    first_response = client.post(
        REGISTER_URL,
        json=payload,
    )

    second_response = client.post(
        REGISTER_URL,
        json={
            **payload,
            "phone": "7777777777",
        },
    )

    assert first_response.status_code == 201
    assert second_response.status_code in (400, 409)


def test_login_returns_access_token(
    client: TestClient,
) -> None:
    password = "StrongPassword@123"

    client.post(
        REGISTER_URL,
        json={
            "full_name": "Login Test",
            "email": "login@example.com",
            "phone": "6666666666",
            "password": password,
        },
    )

    response = client.post(
        LOGIN_URL,
        data={
            "username": "login@example.com",
            "password": password,
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["token_type"].lower() == "bearer"
    assert body["access_token"]


def test_get_current_user(
    client: TestClient,
) -> None:
    email = "currentuser@example.com"
    password = "StrongPassword@123"

    client.post(
        REGISTER_URL,
        json={
            "full_name": "Current User",
            "email": email,
            "phone": "5555555555",
            "password": password,
        },
    )

    login_response = client.post(
        LOGIN_URL,
        data={
            "username": email,
            "password": password,
        },
    )

    token = login_response.json()["access_token"]

    response = client.get(
        ME_URL,
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200
    assert response.json()["email"] == email


def test_get_current_user_without_token_fails(
    client: TestClient,
) -> None:
    response = client.get(ME_URL)

    assert response.status_code == 401