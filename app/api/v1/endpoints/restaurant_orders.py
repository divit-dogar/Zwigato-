from uuid import UUID

from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session
from app.repositories.notification_repository import NotificationRepository
from app.services.notification_service import NotificationService
from app.api.dependencies import get_current_restaurant_owner
from app.db.session import get_db
from app.models.user import User
from app.repositories.restaurant_order_repository import (
    RestaurantOrderRepository,
)
from app.schemas.restaurant_order import (
    OrderStatusResponse,
    OrderStatusUpdate,
    RestaurantOrderResponse,
)
from app.services.restaurant_order_service import (
    RestaurantOrderService,
)

router = APIRouter(
    prefix="/restaurant/orders",
    tags=["Restaurant Orders"],
)


def get_service(
    db: Session = Depends(get_db),
)-> RestaurantOrderService:
    return RestaurantOrderService(
        repository=RestaurantOrderRepository(db),
        notification_service=NotificationService(
            NotificationRepository(db),
        ),
    )


@router.get(
    "",
    response_model=list[RestaurantOrderResponse],
)
def get_orders(
    current_user: User = Depends(get_current_restaurant_owner),
    service: RestaurantOrderService = Depends(get_service),
):
    return service.get_owner_orders(current_user)


@router.get(
    "/{order_id}",
    response_model=RestaurantOrderResponse,
)
def get_order(
    order_id: UUID,
    current_user: User = Depends(get_current_restaurant_owner),
    service: RestaurantOrderService = Depends(get_service),
):
    return service.get_order(
        order_id,
        current_user,
    )


@router.patch(
    "/{order_id}/accept",
    response_model=RestaurantOrderResponse,
)
def accept_order(
    order_id: UUID,
    current_user: User = Depends(get_current_restaurant_owner),
    service: RestaurantOrderService = Depends(get_service),
):
    return service.accept_order(
        order_id,
        current_user,
    )


@router.patch(
    "/{order_id}/reject",
    response_model=RestaurantOrderResponse,
)
def reject_order(
    order_id: UUID,
    current_user: User = Depends(get_current_restaurant_owner),
    service: RestaurantOrderService = Depends(get_service),
):
    return service.reject_order(
        order_id,
        current_user,
    )


@router.patch(
    "/{order_id}/status",
    response_model=OrderStatusResponse,
)
def update_status(
    order_id: UUID,
    data: OrderStatusUpdate,
    current_user: User = Depends(get_current_restaurant_owner),
    service: RestaurantOrderService = Depends(get_service),
):
    order = service.update_status(
        order_id,
        data.status,
        current_user,
    )

    return {
        "message": "Order status updated successfully",
        "order": order,
    }