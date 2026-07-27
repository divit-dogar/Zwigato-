from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.enums import UserRole
from app.core.security import hash_password
from app.models.user import User


REGISTER_URL = "/api/v1/auth/register"
LOGIN_URL = "/api/v1/auth/login"

RESTAURANTS_URL = "/api/v1/restaurants"
MENU_CATEGORIES_URL = "/api/v1/menu-categories"
MENU_ITEMS_URL = "/api/v1/menu-items"
CART_URL = "/api/v1/cart"
ORDERS_URL = "/api/v1/orders"
RESTAURANT_ORDERS_URL = "/api/v1/restaurant/orders"
NOTIFICATIONS_URL = "/api/v1/notifications"


def auth_headers(token: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
    }


def login(
    client: TestClient,
    *,
    email: str,
    password: str,
) -> str:
    response = client.post(
        LOGIN_URL,
        data={
            "username": email,
            "password": password,
        },
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def create_restaurant_owner(
    db_session: Session,
    *,
    email: str,
    phone: str,
    password: str,
) -> User:
    owner = User(
        full_name="Test Restaurant Owner",
        email=email,
        phone=phone,
        password=hash_password(password),
        role=UserRole.RESTAURANT_OWNER,
        is_active=True,
        is_verified=True,
    )

    db_session.add(owner)
    db_session.commit()
    db_session.refresh(owner)

    return owner


def create_customer(
    client: TestClient,
    *,
    email: str,
    phone: str,
    password: str,
) -> str:
    register_response = client.post(
        REGISTER_URL,
        json={
            "full_name": "Test Customer",
            "email": email,
            "phone": phone,
            "password": password,
        },
    )

    assert register_response.status_code == 201

    return login(
        client,
        email=email,
        password=password,
    )


def test_complete_order_and_notification_workflow(
    client: TestClient,
    db_session: Session,
) -> None:
    owner_email = "integration.owner@example.com"
    owner_password = "StrongPassword@123"

    create_restaurant_owner(
        db_session,
        email=owner_email,
        phone="9811111111",
        password=owner_password,
    )

    owner_token = login(
        client,
        email=owner_email,
        password=owner_password,
    )

    owner_headers = auth_headers(owner_token)

    # 1. Restaurant owner creates a restaurant
    restaurant_response = client.post(
        RESTAURANTS_URL,
        json={
            "name": "Integration Kitchen",
            "description": "Restaurant created for integration testing.",
            "address": "Test Street 1",
            "city": "Palwal",
            "state": "Haryana",
            "pincode": "121102",
            "image_url": None,
        },
        headers=owner_headers,
    )

    assert restaurant_response.status_code == 201

    restaurant = restaurant_response.json()
    restaurant_id = restaurant["id"]

    # 2. Restaurant owner creates a menu category
    category_response = client.post(
        MENU_CATEGORIES_URL,
        json={
            "name": "Main Course",
            "description": "Main course test category",
            "restaurant_id": restaurant_id,
        },
        headers=owner_headers,
    )

    assert category_response.status_code == 201

    category_id = category_response.json()["id"]

    # 3. Restaurant owner creates a menu item
    menu_item_response = client.post(
        MENU_ITEMS_URL,
        json={
            "name": "Test Biryani",
            "description": "Biryani used for integration testing",
            "price": 250.0,
            "image_url": None,
            "is_available": True,
            "is_veg": False,
            "preparation_time": 25,
            "category_id": category_id,
        },
        headers=owner_headers,
    )

    assert menu_item_response.status_code == 201

    menu_item_id = menu_item_response.json()["id"]

    # 4. Create and login a customer
    customer_token = create_customer(
        client,
        email="integration.customer@example.com",
        phone="9822222222",
        password="StrongPassword@123",
    )

    customer_headers = auth_headers(customer_token)

    # 5. Customer adds the menu item to the cart
    cart_response = client.post(
        f"{CART_URL}/items",
        json={
            "menu_item_id": menu_item_id,
            "quantity": 2,
        },
        headers=customer_headers,
    )

    assert cart_response.status_code == 200

    cart_body = cart_response.json()

    assert len(cart_body["items"]) == 1
    assert cart_body["items"][0]["quantity"] == 2

    # 6. Customer places the order
    order_response = client.post(
        ORDERS_URL,
        json={
            "delivery_address": "Customer Test Address, Palwal",
            "payment_method": "COD",
        },
        headers=customer_headers,
    )

    assert order_response.status_code == 201

    order = order_response.json()
    order_id = order["id"]

    assert order["restaurant_id"] == restaurant_id
    assert order["status"] == "PENDING"
    assert order["payment_status"] == "PENDING"
    assert order["payment_method"] == "COD"
    assert order["total_amount"] == 500.0
    assert len(order["items"]) == 1

    # 7. The cart should be empty after the order is placed
    empty_cart_response = client.get(
        CART_URL,
        headers=customer_headers,
    )

    assert empty_cart_response.status_code == 200
    assert empty_cart_response.json()["items"] == []

    # 8. Restaurant owner receives a new-order notification
    owner_notifications_response = client.get(
        NOTIFICATIONS_URL,
        headers=owner_headers,
    )

    assert owner_notifications_response.status_code == 200

    owner_notifications = owner_notifications_response.json()

    assert len(owner_notifications) == 1
    assert owner_notifications[0]["title"] == "New Order Received"
    assert owner_notifications[0]["is_read"] is False

    # 9. Restaurant owner accepts the order
    accept_response = client.patch(
        f"{RESTAURANT_ORDERS_URL}/{order_id}/accept",
        headers=owner_headers,
    )

    assert accept_response.status_code == 200
    assert accept_response.json()["status"] == "ACCEPTED"

    # 10. Customer receives the accepted notification
    customer_notifications_response = client.get(
        NOTIFICATIONS_URL,
        headers=customer_headers,
    )

    assert customer_notifications_response.status_code == 200

    customer_notifications = customer_notifications_response.json()

    assert len(customer_notifications) == 1
    assert customer_notifications[0]["title"] == "Order Accepted"
    assert customer_notifications[0]["is_read"] is False

    # 11. Move the order through the remaining lifecycle
    status_flow = [
        "PREPARING",
        "READY",
        "OUT_FOR_DELIVERY",
        "DELIVERED",
    ]

    for new_status in status_flow:
        status_response = client.patch(
            f"{RESTAURANT_ORDERS_URL}/{order_id}/status",
            json={
                "status": new_status,
            },
            headers=owner_headers,
        )

        assert status_response.status_code == 200
        assert status_response.json()["order"]["status"] == new_status

    # 12. Verify final order status
    final_order_response = client.get(
        f"{RESTAURANT_ORDERS_URL}/{order_id}",
        headers=owner_headers,
    )

    assert final_order_response.status_code == 200
    assert final_order_response.json()["status"] == "DELIVERED"

    # 13. Customer should have notifications for each status change
    final_notifications_response = client.get(
        NOTIFICATIONS_URL,
        headers=customer_headers,
    )

    assert final_notifications_response.status_code == 200

    final_notifications = final_notifications_response.json()

    notification_titles = [
        notification["title"]
        for notification in final_notifications
    ]

    assert "Order Accepted" in notification_titles
    assert notification_titles.count("Order Status Updated") == 4