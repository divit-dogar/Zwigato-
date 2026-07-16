from uuid import UUID

from sqlalchemy.orm import Session, selectinload

from app.models.order import Order
from app.models.restaurant import Restaurant


class RestaurantOrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_owner_orders(
        self,
        owner_id: UUID,
    ) -> list[Order]:
        """
        Get all orders belonging to restaurants owned by the logged-in owner.
        """

        return (
            self.db.query(Order)
            .join(Restaurant)
            .options(
                selectinload(Order.items),
                selectinload(Order.user),
                selectinload(Order.restaurant),
            )
            .filter(Restaurant.owner_id == owner_id)
            .order_by(Order.created_at.desc())
            .all()
        )

    def get_order(
        self,
        order_id: UUID,
    ) -> Order | None:
        """
        Get a single order with all relationships.
        """

        return (
            self.db.query(Order)
            .options(
                selectinload(Order.items),
                selectinload(Order.user),
                selectinload(Order.restaurant),
            )
            .filter(Order.id == order_id)
            .first()
        )

    def update(
        self,
        order: Order,
    ) -> Order:
        """
        Save updated order.
        """

        self.db.commit()
        self.db.refresh(order)
        return orderdone