from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.repositories.cart_repository import CartRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.schemas.cart import (
    CartItemCreate,
    CartItemUpdate,
    CartResponse,
)
from app.services.cart_service import CartService

router = APIRouter(
    prefix="/cart",
    tags=["Cart"],
)


def get_cart_service(db: Session) -> CartService:
    return CartService(
        CartRepository(db),
        MenuItemRepository(db),
    )


@router.get(
    "",
    response_model=CartResponse,
)
def get_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = get_cart_service(db)

    return service.get_cart(current_user)


@router.post(
    "/items",
    response_model=CartResponse,
)
def add_item(
    data: CartItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = get_cart_service(db)

    return service.add_item(
        data,
        current_user,
    )


@router.put(
    "/items/{menu_item_id}",
    response_model=CartResponse,
)
def update_item(
    menu_item_id: UUID,
    data: CartItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = get_cart_service(db)

    return service.update_item(
        menu_item_id,
        data,
        current_user,
    )


@router.delete(
    "/items/{menu_item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_item(
    menu_item_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = get_cart_service(db)

    service.remove_item(
        menu_item_id,
        current_user,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.delete(
    "",
    status_code=status.HTTP_204_NO_CONTENT,
)
def clear_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = get_cart_service(db)

    service.clear_cart(current_user)

    return Response(status_code=status.HTTP_204_NO_CONTENT)