from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.core.enums import (
    OrderStatus,
    PaymentMethod,
    PaymentStatus,
)


class OrderItemResponse(BaseModel):
    id: UUID
    menu_item_id: UUID
    quantity: int
    price: float

    model_config = ConfigDict(from_attributes=True)


class OrderCreate(BaseModel):
    delivery_address: str
    payment_method: PaymentMethod


class OrderResponse(BaseModel):
    id: UUID
    user_id: UUID
    restaurant_id: UUID
    total_amount: float
    delivery_address: str
    status: OrderStatus
    payment_status: PaymentStatus
    payment_method: PaymentMethod
    created_at: datetime

    items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)


class OrderListResponse(BaseModel):
    id: UUID
    restaurant_id: UUID
    total_amount: float
    status: OrderStatus
    payment_status: PaymentStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)