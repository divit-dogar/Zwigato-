from uuid import UUID

from fastapi import HTTPException, status

from app.core.enums import OrderStatus
from app.core.logger import get_logger
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.user import User
from app.repositories.cart_repository import CartRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.repositories.order_repository import OrderRepository
from app.schemas.order import OrderCreate
from app.services.notification_service import NotificationService


logger = get_logger(__name__)


class OrderService:
    def __init__(
        self,
        order_repository: OrderRepository,
        cart_repository: CartRepository,
        menu_item_repository: MenuItemRepository,
        notification_service: NotificationService,
    ):
        self.order_repository = order_repository
        self.cart_repository = cart_repository
        self.menu_item_repository = menu_item_repository
        self.notification_service = notification_service

    def get_user_orders(self, user: User):
        return self.order_repository.get_user_orders(user.id)

    def get_order(self, order_id):
        order = self.order_repository.get_by_id(order_id)

        if order is None:
            logger.warning(
                "Order not found | order_id=%s",
                order_id,
            )

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found",
            )

        return order

    def place_order(
        self,
        data: OrderCreate,
        user: User,
    ):
        cart = self.cart_repository.get_by_user_id(user.id)

        if cart is None or not cart.items:
            logger.warning(
                "Order placement rejected: empty cart | user_id=%s",
                user.id,
            )

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cart is empty",
            )

        restaurant = None
        total_amount = 0

        for cart_item in cart.items:
            menu_item = self.menu_item_repository.get_by_id(
                cart_item.menu_item_id
            )

            if menu_item is None:
                logger.warning(
                    "Order placement rejected: menu item not found "
                    "| user_id=%s | menu_item_id=%s",
                    user.id,
                    cart_item.menu_item_id,
                )

                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Menu item not found",
                )

            if restaurant is None:
                restaurant = menu_item.category.restaurant

            elif restaurant.id != menu_item.category.restaurant.id:
                logger.warning(
                    "Order placement rejected: multiple restaurants "
                    "| user_id=%s",
                    user.id,
                )

                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Cart can contain items from only one restaurant",
                )

            total_amount += (
                float(menu_item.price) * cart_item.quantity
            )

        order = Order(
            user_id=user.id,
            restaurant_id=restaurant.id,
            total_amount=total_amount,
            delivery_address=data.delivery_address,
            payment_method=data.payment_method,
        )

        self.order_repository.create_order(order)

        for cart_item in cart.items:
            menu_item = self.menu_item_repository.get_by_id(
                cart_item.menu_item_id
            )

            order_item = OrderItem(
                order_id=order.id,
                menu_item_id=menu_item.id,
                quantity=cart_item.quantity,
                price=menu_item.price,
            )

            self.order_repository.create_order_item(order_item)

        self.cart_repository.clear_cart(cart)

        self.order_repository.commit()
        self.order_repository.refresh(order)

        logger.info(
            "Order placed | order_id=%s | user_id=%s "
            "| restaurant_id=%s | total=%s",
            order.id,
            user.id,
            restaurant.id,
            order.total_amount,
        )

        self.notification_service.create_notification(
            user_id=restaurant.owner_id,
            title="New Order Received",
            message=(
                f"You have received a new order "
                f"from {user.full_name}."
            ),
        )

        return order