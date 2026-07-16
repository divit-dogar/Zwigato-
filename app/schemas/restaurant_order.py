from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.core.enums import (
    OrderStatus,
    PaymentMethod,
    PaymentStatus,
)


class RestaurantOrderResponse(BaseModel):
    id: UUID

    user_id: UUID

    restaurant_id: UUID

    total_amount: float

    delivery_address: str

    status: OrderStatus

    payment_status: PaymentStatus

    payment_method: PaymentMethod

    created_at: datetime

    class Config:
        from_attributes = True


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class OrderStatusResponse(BaseModel):
    message: str

    order: RestaurantOrderResponse