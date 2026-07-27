from fastapi.testclient import TestClient


REGISTER_URL = "/api/v1/auth/register"
LOGIN_URL = "/api/v1/auth/login"
RESTAURANTS_URL = "/api/v1/restaurants"


def register_and_login(
    client: TestClient,
    *,
    email: str,
    phone: str,
    password: str = "StrongPassword@123",
) -> str:
    client.post(
        REGISTER_URL,
        json={
            "full_name": "Test User",
            "email": email,
            "phone": phone,
            "password": password,
        },
    )

    response = client.post(
        LOGIN_URL,
        data={
            "username": email,
            "password": password,
        },
    )

    return response.json()["access_token"]


def test_customer_cannot_create_restaurant(
    client: TestClient,
) -> None:
    token = register_and_login(
        client,
        email="customer2@example.com",
        phone="9000000001",
    )

    response = client.post(
        RESTAURANTS_URL,
        json={
            "name": "Test Restaurant",
            "description": "Test description",
            "address": "Test address",
            "city": "Palwal",
            "state": "Haryana",
            "pincode": "121102",
            "image_url": None,
        },
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 403


def test_restaurant_list_is_public(
    client: TestClient,
) -> None:
    response = client.get(RESTAURANTS_URL)

    assert response.status_code == 200
    assert isinstance(response.json(), list)