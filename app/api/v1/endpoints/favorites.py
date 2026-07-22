from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_customer
from app.db.database import get_db
from app.models.user import User
from app.repositories.favorite_repository import FavoriteRepository
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.favorite import (
    FavoriteCreate,
    FavoriteResponse,
)
from app.services.favorite_service import FavoriteService

router = APIRouter(
    prefix="/favorites",
    tags=["Favorites"],
)


@router.post(
    "",
    response_model=FavoriteResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_favorite(
    data: FavoriteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_customer),
):
    service = FavoriteService(
        FavoriteRepository(db),
        RestaurantRepository(db),
    )

    return service.add_favorite(
        data.restaurant_id,
        current_user,
    )


@router.get(
    "",
    response_model=list[FavoriteResponse],
)
def get_my_favorites(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_customer),
):
    service = FavoriteService(
        FavoriteRepository(db),
        RestaurantRepository(db),
    )

    return service.get_my_favorites(
        current_user,
    )


@router.delete(
    "/{restaurant_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_favorite(
    restaurant_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_customer),
):
    service = FavoriteService(
        FavoriteRepository(db),
        RestaurantRepository(db),
    )

    service.remove_favorite(
        restaurant_id,
        current_user,
    )