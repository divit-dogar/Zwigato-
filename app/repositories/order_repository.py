from uuid import UUID

from sqlalchemy.orm import Session, selectinload

from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.restaurant import Restaurant


class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

   
    # Create Order
  
    def create_order(self, order: Order) -> Order:
        self.db.add(order)
        self.db.flush()
        return order

    def create_order_item(self, item: OrderItem):
        self.db.add(item)

    def commit(self):
        self.db.commit()

    def refresh(self, order: Order):
        self.db.refresh(order)

  
    # Get Order By ID
    
    def get_by_id(self, order_id: UUID) -> Order | None:
        return (
            self.db.query(Order)
            .options(
                selectinload(Order.items),
                selectinload(Order.user),
                selectinload(Order.restaurant),
            )
            .filter(Order.id == order_id)
            .first()
        )

    
    # Customer Orders
   
    def get_user_orders(
        self,
        user_id: UUID,
    ) -> list[Order]:
        return (
            self.db.query(Order)
            .options(
                selectinload(Order.items),
                selectinload(Order.restaurant),
            )
            .filter(Order.user_id == user_id)
            .order_by(Order.created_at.desc())
            .all()
        )

   
    # Restaurant Orders
   
    def get_restaurant_orders(
        self,
        restaurant_id: UUID,
    ) -> list[Order]:
        return (
            self.db.query(Order)
            .options(
                selectinload(Order.items),
                selectinload(Order.user),
            )
            .filter(Order.restaurant_id == restaurant_id)
            .order_by(Order.created_at.desc())
            .all()
        )


    def get_orders_by_owner(
        self,
        owner_id: UUID,
    ) -> list[Order]:
        return (
            self.db.query(Order)
            .join(Restaurant, Restaurant.id == Order.restaurant_id)
            .options(
                selectinload(Order.items),
                selectinload(Order.user),
                selectinload(Order.restaurant),
            )
            .filter(Restaurant.owner_id == owner_id)
            .order_by(Order.created_at.desc())
            .all()
        )
    
    def save(self, order):
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order