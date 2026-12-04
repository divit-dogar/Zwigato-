from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import UserRole
from app.db.base import Base
from app.models.base_model import TimestampMixin, UUIDMixin


if TYPE_CHECKING:
    from app.models.restaurant import Restaurant
    from app.models.cart import Cart
    from app.models.order import Order
    from app.models.review import Review
    from app.models.notification import Notification

class User(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "users"

    full_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
    )

    phone: Mapped[str] = mapped_column(
        String(15),
        unique=True,
        nullable=False,
    )

    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole),
        default=UserRole.CUSTOMER,
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    restaurants: Mapped[list["Restaurant"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    cart: Mapped["Cart"] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
        uselist=False,
        lazy="selectin",
    )

    orders: Mapped[list["Order"]] = relationship(
        back_populates="user",
        lazy="selectin",
    )

    reviews = relationship(
    "Review",
    back_populates="user",
    cascade="all, delete-orphan",
    )

    reviews: Mapped[list["Review"]] = relationship(
    back_populates="user",
    cascade="all, delete-orphan",
    lazy="selectin",
    )

    favorites = relationship(
    "Favorite",
    back_populates="user",
    cascade="all, delete-orphan",
    )

    notifications: Mapped[list["Notification"]] = relationship(
    back_populates="user",
    cascade="all, delete-orphan",
    )