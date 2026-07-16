from uuid import UUID

from sqlalchemy.orm import Session

from app.models.menu_item import MenuItem


class MenuItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, item: MenuItem) -> MenuItem:
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def get_by_id(self, item_id: UUID) -> MenuItem | None:
        return (
            self.db.query(MenuItem)
            .filter(MenuItem.id == item_id)
            .first()
        )

    def get_all(self) -> list[MenuItem]:
        return self.db.query(MenuItem).all()

    def update(self, item: MenuItem) -> MenuItem:
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item: MenuItem) -> None:
        self.db.delete(item)
        self.db.commit()