from uuid import UUID

from sqlalchemy.orm import Session, selectinload

from app.models.review import Review


class ReviewRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, review: Review) -> Review:
        self.db.add(review)
        self.db.commit()
        self.db.refresh(review)
        return review

    def get_by_id(self, review_id: UUID) -> Review | None:
        return (
            self.db.query(Review)
            .options(
                selectinload(Review.user),
                selectinload(Review.restaurant),
            )
            .filter(Review.id == review_id)
            .first()
        )

    def get_restaurant_reviews(
        self,
        restaurant_id: UUID,
    ) -> list[Review]:
        return (
            self.db.query(Review)
            .filter(Review.restaurant_id == restaurant_id)
            .order_by(Review.created_at.desc())
            .all()
        )

    def get_user_reviews(
        self,
        user_id: UUID,
    ) -> list[Review]:
        return (
            self.db.query(Review)
            .filter(Review.user_id == user_id)
            .order_by(Review.created_at.desc())
            .all()
        )

    def update(self, review: Review) -> Review:
        self.db.commit()
        self.db.refresh(review)
        return review

    def delete(self, review: Review) -> None:
        self.db.delete(review)
        self.db.commit()