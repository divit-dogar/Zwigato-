import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base_model import TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.menu_category import MenuCategory
    from app.models.cart_item import CartItem
    from app.models.order_item import OrderItem

class MenuItem(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "menu_items"

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    price: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    image_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    is_available: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    is_veg: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    preparation_time: Mapped[int] = mapped_column(
        nullable=False,
    )

    category_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "menu_categories.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    category: Mapped["MenuCategory"] = relationship(
        back_populates="menu_items",
    )

    cart_items: Mapped[list["CartItem"]] = relationship(
    back_populates="menu_item",
    cascade="all, delete-orphan",
    )

    order_items: Mapped[list["OrderItem"]] = relationship(
    back_populates="menu_item",
    cascade="all, delete-orphan",
    )