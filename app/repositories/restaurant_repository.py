from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.restaurant import Restaurant


class RestaurantRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        restaurant: Restaurant,
    ) -> Restaurant:
        self.db.add(restaurant)
        self.db.commit()
        self.db.refresh(restaurant)
        return restaurant

    def get_by_id(
        self,
        restaurant_id: UUID,
    ) -> Restaurant | None:
        stmt = select(Restaurant).where(
            Restaurant.id == restaurant_id
        )
        return self.db.scalar(stmt)

    def get_all(self) -> list[Restaurant]:
        stmt = select(Restaurant)
        return list(self.db.scalars(stmt).all())

    def get_by_owner(
        self,
        owner_id: UUID,
    ) -> list[Restaurant]:
        stmt = select(Restaurant).where(
            Restaurant.owner_id == owner_id
        )
        return list(self.db.scalars(stmt).all())

    def update(
        self,
        restaurant: Restaurant,
    ) -> Restaurant:
        self.db.commit()
        self.db.refresh(restaurant)
        return restaurant

    def delete(
        self,
        restaurant: Restaurant,
    ):
        self.db.delete(restaurant)
        self.db.commit()