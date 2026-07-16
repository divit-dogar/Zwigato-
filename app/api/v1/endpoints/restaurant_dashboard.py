from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.repositories.restaurant_dashboard_repository import (
    RestaurantDashboardRepository,
)
from app.schemas.restaurant_dashboard import (
    DashboardSummaryResponse,
    RevenueResponse,
    TopSellingItemResponse,
    RecentOrderResponse,
)
from app.services.restaurant_dashboard_service import (
    RestaurantDashboardService,
)

router = APIRouter(
    prefix="/restaurant/dashboard",
    tags=["Restaurant Dashboard"],
)


def get_service(
    db: Session = Depends(get_db),
):
    repository = RestaurantDashboardRepository(db)
    return RestaurantDashboardService(repository)


@router.get(
    "",
    response_model=DashboardSummaryResponse,
)
def dashboard_summary(
    current_user: User = Depends(get_current_user),
    service: RestaurantDashboardService = Depends(get_service),
):
    return service.get_dashboard_summary(current_user)


@router.get(
    "/revenue",
    response_model=RevenueResponse,
)
def revenue(
    current_user: User = Depends(get_current_user),
    service: RestaurantDashboardService = Depends(get_service),
):
    return service.get_revenue(current_user)


@router.get(
    "/top-items",
    response_model=list[TopSellingItemResponse],
)
def top_items(
    current_user: User = Depends(get_current_user),
    service: RestaurantDashboardService = Depends(get_service),
):
    return service.get_top_items(current_user)


@router.get(
    "/recent-orders",
    response_model=list[RecentOrderResponse],
)
def recent_orders(
    current_user: User = Depends(get_current_user),
    service: RestaurantDashboardService = Depends(get_service),
):
    orders = service.get_recent_orders(current_user)

    return [
        {
            "order_id": str(order.id),
            "customer_name": order.user.full_name,
            "total_amount": float(order.total_amount),
            "status": order.status.value,
        }
        for order in orders
    ]