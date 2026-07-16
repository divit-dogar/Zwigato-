from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.repositories.order_repository import OrderRepository
from app.core.enums import UserRole
from app.core.permissions import require_roles
from app.db.session import get_db
from app.models.user import User
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.restaurant import (
    RestaurantCreate,
    RestaurantListResponse,
    RestaurantResponse,
    RestaurantUpdate,
)
from app.services.restaurant_service import RestaurantService

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"],
)


@router.post(
    "",
    response_model=RestaurantResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_restaurant(
    data: RestaurantCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    repository = RestaurantRepository(db)
    order_repository = OrderRepository(db)

    service = RestaurantService(
        repository=repository,
        order_repository=order_repository,
    )

    return service.create(data, current_user)


@router.get(
    "",
    response_model=list[RestaurantListResponse],
)
def get_restaurants(
    db: Session = Depends(get_db),
):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    return service.get_all()


@router.get(
    "/{restaurant_id}",
    response_model=RestaurantResponse,
)
def get_restaurant(
    restaurant_id: UUID,
    db: Session = Depends(get_db),
):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    return service.get_by_id(restaurant_id)


@router.put(
    "/{restaurant_id}",
    response_model=RestaurantResponse,
)
def update_restaurant(
    restaurant_id: UUID,
    data: RestaurantUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    return service.update(
        restaurant_id,
        data,
        current_user,
    )


@router.delete(
    "/{restaurant_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_restaurant(
    restaurant_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    service.delete(
        restaurant_id,
        current_user,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)