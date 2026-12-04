import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.base_model import TimestampMixin, UUIDMixin

if TYPE_CHECKING:
    from app.models.menu_category import MenuCategory
    from app.models.order import Order
    from app.models.user import User
    from app.models.review import Review 

class Restaurant(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "restaurants"

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    address: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    city: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    state: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    pincode: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
    )

    image_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    is_open: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    owner_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    owner: Mapped["User"] = relationship(
        back_populates="restaurants",
        lazy="selectin",
    )

    categories: Mapped[list["MenuCategory"]] = relationship(
        back_populates="restaurant",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    orders: Mapped[list["Order"]] = relationship(
        back_populates="restaurant",
        lazy="selectin",
    )

    reviews = relationship(
    "Review",
    back_populates="restaurant",
    cascade="all, delete-orphan",
    )

    reviews: Mapped[list["Review"]] = relationship(
    back_populates="restaurant",
    cascade="all, delete-orphan",
    lazy="selectin",
    )

    favorites = relationship(
    "Favorite",
    back_populates="restaurant",
    cascade="all, delete-orphan",
    )