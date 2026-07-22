from uuid import UUID

from fastapi import HTTPException, status

from app.core.enums import OrderStatus, UserRole
from app.models.user import User
from app.repositories.restaurant_order_repository import (
    RestaurantOrderRepository,
)
from app.services.notification_service import NotificationService

class RestaurantOrderService:
    def __init__(
        self,
        repository: RestaurantOrderRepository,
        notification_service: NotificationService,
    ):
        self.repository = repository
        self.notification_service = notification_service

    def get_owner_orders(
        self,
        current_user: User,
    ):
        if current_user.role != UserRole.RESTAURANT_OWNER:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only restaurant owners can access orders",
            )

        return self.repository.get_owner_orders(current_user.id)

    def get_order(
        self,
        order_id: UUID,
        current_user: User,
    ):
        order = self.repository.get_order(order_id)

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found",
            )

        if order.restaurant.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized to access this order",
            )

        return order

    def accept_order(
        self,
        order_id: UUID,
        current_user: User,
    ):
        order = self.get_order(order_id, current_user)

        if order.status != OrderStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only pending orders can be accepted",
            )

        order.status = OrderStatus.ACCEPTED
        order = self.repository.update(order)

        self._notify_customer(
            order,
            title="Order Accepted",
            message="Your order has been accepted by the restaurant.",
        )
        return order

    def reject_order(
        self,
        order_id: UUID,
        current_user: User,
    ):
        order = self.get_order(order_id, current_user)

        if order.status != OrderStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only pending orders can be rejected",
            )

        order.status = OrderStatus.CANCELLED
        order = self.repository.update(order)

        self._notify_customer(
            order,
            title="Order Cancelled",
            message="Your order was rejected by the restaurant.",
        )

        return order

    def update_status(
        self,
        order_id: UUID,
        new_status: OrderStatus,
        current_user: User,
    ):
        order = self.get_order(order_id, current_user)

        valid_transitions = {
            OrderStatus.ACCEPTED: [OrderStatus.PREPARING],
            OrderStatus.PREPARING: [OrderStatus.READY],
            OrderStatus.READY: [OrderStatus.OUT_FOR_DELIVERY],
            OrderStatus.OUT_FOR_DELIVERY: [OrderStatus.DELIVERED],
        }

        allowed = valid_transitions.get(order.status, [])

        if new_status not in allowed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Cannot change order status from {order.status.value} to {new_status.value}",
            )

        order.status = new_status
        order = self.repository.update(order)

        status_messages = {
            OrderStatus.PREPARING: "The restaurant is preparing your order.",
            OrderStatus.READY: "Your order is ready.",
            OrderStatus.OUT_FOR_DELIVERY: "Your order is out for delivery.",
            OrderStatus.DELIVERED: "Your order has been delivered.",
        }

        self._notify_customer(
            order,
            title="Order Status Updated",
            message=status_messages.get(
                new_status,
                f"Your order status is now {new_status.value}.",
            ),
        )

        return order
    def _notify_customer(
        self,
        order,
        title: str,
        message: str,
    ) -> None:
        self.notification_service.create_notification(
            user_id=order.user_id,
            title=title,
            message=message,
        )
