from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.core.enums import UserRole
from app.core.permissions import require_roles
from app.db.session import get_db
from app.models.user import User
from app.repositories.menu_category_repository import MenuCategoryRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.menu_item import (
    MenuItemCreate,
    MenuItemListResponse,
    MenuItemResponse,
    MenuItemUpdate,
)
from app.services.menu_item_service import MenuItemService

router = APIRouter(
    prefix="/menu-items",
    tags=["Menu Items"],
)


@router.post(
    "",
    response_model=MenuItemResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_menu_item(
    data: MenuItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    service = MenuItemService(
        MenuItemRepository(db),
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.create(data, current_user)


@router.get(
    "",
    response_model=list[MenuItemListResponse],
)
def get_menu_items(
    db: Session = Depends(get_db),
):
    service = MenuItemService(
        MenuItemRepository(db),
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.get_all()


@router.get(
    "/{item_id}",
    response_model=MenuItemResponse,
)
def get_menu_item(
    item_id: UUID,
    db: Session = Depends(get_db),
):
    service = MenuItemService(
        MenuItemRepository(db),
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.get_by_id(item_id)


@router.put(
    "/{item_id}",
    response_model=MenuItemResponse,
)
def update_menu_item(
    item_id: UUID,
    data: MenuItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    service = MenuItemService(
        MenuItemRepository(db),
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    return service.update(
        item_id,
        data,
        current_user,
    )


@router.delete(
    "/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_menu_item(
    item_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.ADMIN,
            UserRole.RESTAURANT_OWNER,
        )
    ),
):
    service = MenuItemService(
        MenuItemRepository(db),
        MenuCategoryRepository(db),
        RestaurantRepository(db),
    )

    service.delete(
        item_id,
        current_user,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)