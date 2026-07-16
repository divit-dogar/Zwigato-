from fastapi import HTTPException, status

from app.models.cart import Cart
from app.models.cart_item import CartItem
from app.models.user import User
from app.repositories.cart_repository import CartRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.schemas.cart import CartItemCreate, CartItemUpdate


class CartService:
    def __init__(
        self,
        cart_repository: CartRepository,
        menu_item_repository: MenuItemRepository,
    ):
        self.cart_repository = cart_repository
        self.menu_item_repository = menu_item_repository

    def _get_or_create_cart(self, user: User) -> Cart:
        cart = self.cart_repository.get_by_user_id(user.id)

        if cart is None:
            cart = Cart(user_id=user.id)
            cart = self.cart_repository.create_cart(cart)

        return cart

    def get_cart(self, user: User):
        return self._get_or_create_cart(user)

    def add_item(
        self,
        data: CartItemCreate,
        user: User,
    ):
        cart = self._get_or_create_cart(user)

        menu_item = self.menu_item_repository.get_by_id(
            data.menu_item_id
        )

        if menu_item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Menu item not found",
            )

        item = self.cart_repository.get_item(
            cart.id,
            data.menu_item_id,
        )

        if item:
            item.quantity += data.quantity
            self.cart_repository.update()
            return cart

        item = CartItem(
            cart_id=cart.id,
            menu_item_id=data.menu_item_id,
            quantity=data.quantity,
        )

        self.cart_repository.add_item(item)

        return self._get_or_create_cart(user)

    def update_item(
        self,
        menu_item_id,
        data: CartItemUpdate,
        user: User,
    ):
        cart = self._get_or_create_cart(user)

        item = self.cart_repository.get_item(
            cart.id,
            menu_item_id,
        )

        if item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item not found in cart",
            )

        item.quantity = data.quantity
        self.cart_repository.update()

        return self._get_or_create_cart(user)

    def remove_item(
        self,
        menu_item_id,
        user: User,
    ):
        cart = self._get_or_create_cart(user)

        item = self.cart_repository.get_item(
            cart.id,
            menu_item_id,
        )

        if item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item not found in cart",
            )

        self.cart_repository.delete_item(item)

    def clear_cart(self, user: User):
        cart = self._get_or_create_cart(user)
        self.cart_repository.clear_cart(cart)