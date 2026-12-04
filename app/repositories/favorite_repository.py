from uuid import UUID

from sqlalchemy.orm import Session

from app.models.favorite import Favorite


class FavoriteRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        favorite: Favorite,
    ) -> Favorite:
        self.db.add(favorite)
        self.db.commit()
        self.db.refresh(favorite)
        return favorite

    def get(
        self,
        user_id: UUID,
        restaurant_id: UUID,
    ) -> Favorite | None:
        return (
            self.db.query(Favorite)
            .filter(
                Favorite.user_id == user_id,
                Favorite.restaurant_id == restaurant_id,
            )
            .first()
        )

    def get_user_favorites(
        self,
        user_id: UUID,
    ) -> list[Favorite]:
        return (
            self.db.query(Favorite)
            .filter(Favorite.user_id == user_id)
            .all()
        )

    def delete(
        self,
        favorite: Favorite,
    ):
        self.db.delete(favorite)
        self.db.commit()