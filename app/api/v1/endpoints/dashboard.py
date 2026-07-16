from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_restaurant_owner
from app.db.session import get_db
from app.models.user import User
from app.schemas.dashboard import RestaurantDashboardResponse
from app.services.dashboard_service import DashboardService

router = APIRouter(
    prefix="/restaurant",
    tags=["Restaurant Dashboard"],
)


@router.get(
    "/dashboard",
    response_model=RestaurantDashboardResponse,
)
def restaurant_dashboard(
    current_user: User = Depends(get_current_restaurant_owner),
    db: Session = Depends(get_db),
):
    service = DashboardService(db)

    return service.get_dashboard(current_user.id)