from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.restaurant import (
    RestaurantCreate,
    RestaurantResponse,
)
from app.services.restaurant_service import RestaurantService

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"],
)


@router.post(
    "/",
    response_model=RestaurantResponse,
    status_code=201,
)
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    return service.create_restaurant(
        restaurant,
        current_user.id,
    )


@router.get(
    "/",
    response_model=list[RestaurantResponse],
)
def get_restaurants(
    db: Session = Depends(get_db),
):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    return service.get_all_restaurants()


@router.get(
    "/me",
    response_model=list[RestaurantResponse],
)
def my_restaurants(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    return service.get_my_restaurants(
        current_user.id,
    )