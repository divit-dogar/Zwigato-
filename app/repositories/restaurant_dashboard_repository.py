from datetime import date, timedelta

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.enums import OrderStatus, PaymentStatus
from app.models.menu_item import MenuItem
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.restaurant import Restaurant
from app.models.user import User


class RestaurantDashboardRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_summary(self, owner: User):

        restaurant_ids = (
            self.db.query(Restaurant.id)
            .filter(Restaurant.owner_id == owner.id)
            .subquery()
        )

        today = date.today()

        today_orders = (
            self.db.query(func.count(Order.id))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                func.date(Order.created_at) == today,
            )
            .scalar()
            or 0
        )

        today_revenue = (
            self.db.query(func.coalesce(func.sum(Order.total_amount), 0))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                func.date(Order.created_at) == today,
                Order.payment_status == PaymentStatus.SUCCESS,
            )
            .scalar()
            or 0
        )

        total_orders = (
            self.db.query(func.count(Order.id))
            .filter(Order.restaurant_id.in_(restaurant_ids))
            .scalar()
            or 0
        )

        total_revenue = (
            self.db.query(func.coalesce(func.sum(Order.total_amount), 0))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.payment_status == PaymentStatus.SUCCESS,
            )
            .scalar()
            or 0
        )

        pending_orders = (
            self.db.query(func.count(Order.id))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.status == OrderStatus.PENDING,
            )
            .scalar()
            or 0
        )

        accepted_orders = (
            self.db.query(func.count(Order.id))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.status == OrderStatus.ACCEPTED,
            )
            .scalar()
            or 0
        )

        preparing_orders = (
            self.db.query(func.count(Order.id))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.status == OrderStatus.PREPARING,
            )
            .scalar()
            or 0
        )

        delivered_orders = (
            self.db.query(func.count(Order.id))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.status == OrderStatus.DELIVERED,
            )
            .scalar()
            or 0
        )

        cancelled_orders = (
            self.db.query(func.count(Order.id))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.status == OrderStatus.CANCELLED,
            )
            .scalar()
            or 0
        )

        return {
            "today_orders": today_orders,
            "today_revenue": float(today_revenue),
            "total_orders": total_orders,
            "total_revenue": float(total_revenue),
            "pending_orders": pending_orders,
            "accepted_orders": accepted_orders,
            "preparing_orders": preparing_orders,
            "delivered_orders": delivered_orders,
            "cancelled_orders": cancelled_orders,
        }

    def get_revenue(self, owner: User):

        restaurant_ids = (
            self.db.query(Restaurant.id)
            .filter(Restaurant.owner_id == owner.id)
            .subquery()
        )

        today = date.today()
        week = today - timedelta(days=7)
        month = today.replace(day=1)

        today_revenue = (
            self.db.query(func.coalesce(func.sum(Order.total_amount), 0))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                func.date(Order.created_at) == today,
                Order.payment_status == PaymentStatus.SUCCESS,
            )
            .scalar()
            or 0
        )

        week_revenue = (
            self.db.query(func.coalesce(func.sum(Order.total_amount), 0))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.created_at >= week,
                Order.payment_status == PaymentStatus.SUCCESS,
            )
            .scalar()
            or 0
        )

        month_revenue = (
            self.db.query(func.coalesce(func.sum(Order.total_amount), 0))
            .filter(
                Order.restaurant_id.in_(restaurant_ids),
                Order.created_at >= month,
                Order.payment_status == PaymentStatus.SUCCESS,
            )
            .scalar()
            or 0
        )

        return {
            "today": float(today_revenue),
            "this_week": float(week_revenue),
            "this_month": float(month_revenue),
        }

    def get_top_items(self, owner: User):

        return (
            self.db.query(
                MenuItem.name,
                func.sum(OrderItem.quantity).label("quantity_sold"),
            )
            .join(OrderItem, OrderItem.menu_item_id == MenuItem.id)
            .join(Order, Order.id == OrderItem.order_id)
            .join(Restaurant, Restaurant.id == Order.restaurant_id)
            .filter(Restaurant.owner_id == owner.id)
            .group_by(MenuItem.name)
            .order_by(func.sum(OrderItem.quantity).desc())
            .limit(5)
            .all()
        )

    def get_recent_orders(self, owner: User):

        return (
            self.db.query(Order)
            .join(Restaurant)
            .filter(Restaurant.owner_id == owner.id)
            .order_by(Order.created_at.desc())
            .limit(10)
            .all()
        )