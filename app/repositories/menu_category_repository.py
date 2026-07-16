from uuid import UUID

from sqlalchemy.orm import Session

from app.models.menu_category import MenuCategory


class MenuCategoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, category: MenuCategory) -> MenuCategory:
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def get_by_id(self, category_id: UUID) -> MenuCategory | None:
        return (
            self.db.query(MenuCategory)
            .filter(MenuCategory.id == category_id)
            .first()
        )

    def get_all(self) -> list[MenuCategory]:
        return self.db.query(MenuCategory).all()

    def update(self, category: MenuCategory) -> MenuCategory:
        self.db.commit()
        self.db.refresh(category)
        return category

    def delete(self, category: MenuCategory) -> None:
        self.db.delete(category)
        self.db.commit()