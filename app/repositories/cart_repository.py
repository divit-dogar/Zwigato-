from uuid import UUID

from sqlalchemy.orm import Session, selectinload

from app.models.cart import Cart
from app.models.cart_item import CartItem


class CartRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_user_id(self, user_id: UUID) -> Cart | None:
        return (
            self.db.query(Cart)
            .options(selectinload(Cart.items))
            .filter(Cart.user_id == user_id)
            .first()
        )

    def create_cart(self, cart: Cart) -> Cart:
        self.db.add(cart)
        self.db.commit()
        self.db.refresh(cart)
        return cart

    def get_item(
        self,
        cart_id: UUID,
        menu_item_id: UUID,
    ) -> CartItem | None:
        return (
            self.db.query(CartItem)
            .filter(
                CartItem.cart_id == cart_id,
                CartItem.menu_item_id == menu_item_id,
            )
            .first()
        )

    def add_item(self, item: CartItem) -> CartItem:
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def update(self):
        self.db.commit()

    def delete_item(self, item: CartItem):
        self.db.delete(item)
        self.db.commit()

    def clear_cart(self, cart: Cart):
        for item in cart.items:
            self.db.delete(item)

    def commit(self):
        self.db.commit()