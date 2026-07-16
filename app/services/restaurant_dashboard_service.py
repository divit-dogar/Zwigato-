from app.models.user import User
from app.repositories.restaurant_dashboard_repository import (
    RestaurantDashboardRepository,
)


class RestaurantDashboardService:

    def __init__(self, repository: RestaurantDashboardRepository):
        self.repository = repository

    def get_dashboard_summary(
        self,
        current_user: User,
    ):
        return self.repository.get_summary(current_user)

    def get_revenue(
        self,
        current_user: User,
    ):
        return self.repository.get_revenue(current_user)

    def get_top_items(
        self,
        current_user: User,
    ):
        return self.repository.get_top_items(current_user)

    def get_recent_orders(
        self,
        current_user: User,
    ):
        return self.repository.get_recent_orders(current_user)