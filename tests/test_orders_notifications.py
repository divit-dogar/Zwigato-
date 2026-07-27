from fastapi.testclient import TestClient


REGISTER_URL = "/api/v1/auth/register"
LOGIN_URL = "/api/v1/auth/login"
ORDERS_URL = "/api/v1/orders"
NOTIFICATIONS_URL = "/api/v1/notifications"


def create_customer_token(
    client: TestClient,
    *,
    email: str,
    phone: str,
    password: str = "StrongPassword@123",
) -> str:
    register_response = client.post(
        REGISTER_URL,
        json={
            "full_name": "Order Test Customer",
            "email": email,
            "phone": phone,
            "password": password,
        },
    )

    assert register_response.status_code == 201

    login_response = client.post(
        LOGIN_URL,
        data={
            "username": email,
            "password": password,
        },
    )

    assert login_response.status_code == 200

    return login_response.json()["access_token"]


def auth_headers(token: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
    }


def test_place_order_without_token_fails(
    client: TestClient,
) -> None:
    response = client.post(
        ORDERS_URL,
        json={
            "delivery_address": "Palwal, Haryana",
            "payment_method": "COD",
        },
    )

    assert response.status_code == 401


def test_place_order_with_empty_cart_fails(
    client: TestClient,
) -> None:
    token = create_customer_token(
        client,
        email="emptycartorder@example.com",
        phone="9333333333",
    )

    response = client.post(
        ORDERS_URL,
        json={
            "delivery_address": "Palwal, Haryana",
            "payment_method": "COD",
        },
        headers=auth_headers(token),
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Cart is empty"


def test_get_orders_without_token_fails(
    client: TestClient,
) -> None:
    response = client.get(ORDERS_URL)

    assert response.status_code == 401


def test_customer_initially_has_no_orders(
    client: TestClient,
) -> None:
    token = create_customer_token(
        client,
        email="noorders@example.com",
        phone="9444444444",
    )

    response = client.get(
        ORDERS_URL,
        headers=auth_headers(token),
    )

    assert response.status_code == 200
    assert response.json() == []


def test_get_notifications_without_token_fails(
    client: TestClient,
) -> None:
    response = client.get(NOTIFICATIONS_URL)

    assert response.status_code == 401


def test_customer_initially_has_no_notifications(
    client: TestClient,
) -> None:
    token = create_customer_token(
        client,
        email="nonotifications@example.com",
        phone="9555555555",
    )

    response = client.get(
        NOTIFICATIONS_URL,
        headers=auth_headers(token),
    )

    assert response.status_code == 200
    assert response.json() == []


def test_mark_unknown_notification_as_read_fails(
    client: TestClient,
) -> None:
    token = create_customer_token(
        client,
        email="unknownnotification@example.com",
        phone="9666666666",
    )

    notification_id = "11111111-1111-1111-1111-111111111111"

    response = client.patch(
        f"{NOTIFICATIONS_URL}/{notification_id}/read",
        headers=auth_headers(token),
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Notification not found"


def test_delete_unknown_notification_fails(
    client: TestClient,
) -> None:
    token = create_customer_token(
        client,
        email="deletenotification@example.com",
        phone="9777777777",
    )

    notification_id = "22222222-2222-2222-2222-222222222222"

    response = client.delete(
        f"{NOTIFICATIONS_URL}/{notification_id}",
        headers=auth_headers(token),
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Notification not found"