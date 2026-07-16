from uuid import UUID

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.enums import OrderStatus
from app.models.order import Order
from app.models.restaurant import Restaurant


class DashboardRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_dashboard(self, owner_id: UUID):
        orders = (
            self.db.query(Order)
            .join(Restaurant)
            .filter(Restaurant.owner_id == owner_id)
        )

        total_orders = orders.count()

        pending_orders = (
            orders.filter(
                Order.status == OrderStatus.PENDING
            ).count()
        )

        accepted_orders = (
            orders.filter(
                Order.status == OrderStatus.ACCEPTED
            ).count()
        )

        delivered_orders = (
            orders.filter(
                Order.status == OrderStatus.DELIVERED
            ).count()
        )

        cancelled_orders = (
            orders.filter(
                Order.status == OrderStatus.CANCELLED
            ).count()
        )

        total_revenue = (
            self.db.query(
                func.coalesce(func.sum(Order.total_amount), 0)
            )
            .join(Restaurant)
            .filter(
                Restaurant.owner_id == owner_id,
                Order.status == OrderStatus.DELIVERED,
            )
            .scalar()
        )

        return {
            "total_orders": total_orders,
            "pending_orders": pending_orders,
            "accepted_orders": accepted_orders,
            "delivered_orders": delivered_orders,
            "cancelled_orders": cancelled_orders,
            "total_revenue": float(total_revenue),
        }