from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.core.enums import UserRole
from app.core.permissions import require_roles
from app.db.session import get_db
from app.models.user import User
from app.repositories.menu_category_repository import MenuCategoryRepository
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.menu_category import (
    MenuCategoryCreate,
    MenuCategoryListResponse,
    MenuCategoryResponse,
    MenuCategoryUpdate,
)
from app.services.menu_category_service import MenuCategoryService

router = APIRouter(
    prefix="/menu-categories",
    tags=["Menu Categories"],
)


@router.post(
    "",
    response_model=MenuCategoryResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_category(
    data: MenuCategoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    service = MenuCategoryService(
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.create(data, current_user)


@router.get(
    "",
    response_model=list[MenuCategoryListResponse],
)
def get_categories(
    db: Session = Depends(get_db),
):
    service = MenuCategoryService(
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.get_all()


@router.get(
    "/{category_id}",
    response_model=MenuCategoryResponse,
)
def get_category(
    category_id: UUID,
    db: Session = Depends(get_db),
):
    service = MenuCategoryService(
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.get_by_id(category_id)


@router.put(
    "/{category_id}",
    response_model=MenuCategoryResponse,
)
def update_category(
    category_id: UUID,
    data: MenuCategoryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    service = MenuCategoryService(
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.update(
        category_id,
        data,
        current_user,
    )


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_category(
    category_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    service = MenuCategoryService(
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    service.delete(
        category_id,
        current_user,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)