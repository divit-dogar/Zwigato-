from fastapi.testclient import TestClient


REGISTER_URL = "/api/v1/auth/register"
LOGIN_URL = "/api/v1/auth/login"
CART_URL = "/api/v1/cart"


def create_customer_token(
    client: TestClient,
    *,
    email: str = "cartuser@example.com",
    phone: str = "9111111111",
    password: str = "StrongPassword@123",
) -> str:
    client.post(
        REGISTER_URL,
        json={
            "full_name": "Cart User",
            "email": email,
            "phone": phone,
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

    assert login_response.status_code == 200
    return login_response.json()["access_token"]


def test_get_cart_without_token_fails(
    client: TestClient,
) -> None:
    response = client.get(CART_URL)

    assert response.status_code == 401


def test_customer_has_empty_cart_initially(
    client: TestClient,
) -> None:
    token = create_customer_token(client)

    response = client.get(
        CART_URL,
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["user_id"]
    assert body["items"] == []


def test_add_invalid_menu_item_fails(
    client: TestClient,
) -> None:
    token = create_customer_token(
        client,
        email="invalidmenu@example.com",
        phone="9222222222",
    )

    response = client.post(
        f"{CART_URL}/items",
        json={
            "menu_item_id": "11111111-1111-1111-1111-111111111111",
            "quantity": 1,
        },
        headers={
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 404