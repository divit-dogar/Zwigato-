from fastapi import HTTPException, status

from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.user import User
from app.repositories.cart_repository import CartRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.repositories.order_repository import OrderRepository
from app.schemas.order import OrderCreate
from app.services.notification_service import NotificationService

from uuid import UUID
from app.core.enums import OrderStatus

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
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Menu item not found",
                )

            if restaurant is None:
                restaurant = menu_item.category.restaurant

            elif restaurant.id != menu_item.category.restaurant.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Cart can contain items from only one restaurant",
                )

            total_amount += float(menu_item.price) * cart_item.quantity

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
        
        self.notification_service.create_notification(
            user_id=restaurant.owner_id,
            title="New Order Received",
            message=f"You have received a new order from {user.full_name}.",
        )
        
        return order
    
    def update_order_status(
        self,
        order_id: UUID,
        order_status: OrderStatus,
        current_user: User,
    ):
        order = self.order_repository.get_by_id(order_id)

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found",
            )

        if order.restaurant.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not allowed to update this order",
            )

        order.status = order_status

        self.order_repository.save(order)

        self.notification_service.create_notification(
            user_id=order.user_id,
            title="Order Status Updated",
            message=f"Your order is now {order_status.value}.",
        )

        return order