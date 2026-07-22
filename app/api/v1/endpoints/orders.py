from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.repositories.cart_repository import CartRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.repositories.notification_repository import NotificationRepository
from app.repositories.order_repository import OrderRepository
from app.schemas.order import (
    OrderCreate,
    OrderListResponse,
    OrderResponse,
)

from app.schemas.order_status import OrderStatusUpdate
from app.api.dependencies import get_current_restaurant_owner

from app.services.notification_service import NotificationService
from app.services.order_service import OrderService

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


@router.post(
    "",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
def place_order(
    data: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = OrderService(
        OrderRepository(db),
        CartRepository(db),
        MenuItemRepository(db),
        NotificationService(
            NotificationRepository(db),
        ),
    )

    return service.place_order(
        data,
        current_user,
    )


@router.get(
    "",
    response_model=list[OrderListResponse],
)
def get_my_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = OrderService(
        OrderRepository(db),
        CartRepository(db),
        MenuItemRepository(db),
        NotificationService(
            NotificationRepository(db),
        ),
    )

    return service.get_user_orders(current_user)


@router.get(
    "/{order_id}",
    response_model=OrderResponse,
)
def get_order(
    order_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = OrderService(
        OrderRepository(db),
        CartRepository(db),
        MenuItemRepository(db),
        NotificationService(
            NotificationRepository(db),
        ),
    )

    return service.get_order(order_id)

@router.patch(
    "/{order_id}/status",
    response_model=OrderResponse,
)
def update_order_status(
    order_id: UUID,
    data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_restaurant_owner),
):
    service = OrderService(
        OrderRepository(db),
        CartRepository(db),
        MenuItemRepository(db),
        NotificationService(
            NotificationRepository(db),
        ),
    )

    return service.update_order_status(
        order_id=order_id,
        order_status=data.status,
        current_user=current_user,
    )