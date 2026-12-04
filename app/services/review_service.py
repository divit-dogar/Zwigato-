from uuid import UUID

from fastapi import HTTPException, status

from app.models.review import Review
from app.models.user import User
from app.repositories.restaurant_repository import RestaurantRepository
from app.repositories.review_repository import ReviewRepository
from app.schemas.review import ReviewCreate, ReviewUpdate


class ReviewService:
    def __init__(
        self,
        review_repository: ReviewRepository,
        restaurant_repository: RestaurantRepository,
    ):
        self.review_repository = review_repository
        self.restaurant_repository = restaurant_repository

    def create_review(
        self,
        data: ReviewCreate,
        current_user: User,
    ) -> Review:
        restaurant = self.restaurant_repository.get_by_id(data.restaurant_id)

        if restaurant is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Restaurant not found",
            )

        review = Review(
            user_id=current_user.id,
            restaurant_id=data.restaurant_id,
            rating=data.rating,
            comment=data.comment,
        )

        return self.review_repository.create(review)

    def get_review(
        self,
        review_id: UUID,
    ) -> Review:
        review = self.review_repository.get_by_id(review_id)

        if review is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Review not found",
            )

        return review

    def get_restaurant_reviews(
        self,
        restaurant_id: UUID,
    ) -> list[Review]:
        return self.review_repository.get_restaurant_reviews(
            restaurant_id
        )

    def get_my_reviews(
        self,
        current_user: User,
    ) -> list[Review]:
        return self.review_repository.get_user_reviews(
            current_user.id
        )

    def update_review(
        self,
        review_id: UUID,
        data: ReviewUpdate,
        current_user: User,
    ) -> Review:
        review = self.get_review(review_id)

        if review.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can update only your own review",
            )

        update_data = data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(review, key, value)

        return self.review_repository.update(review)

    def delete_review(
        self,
        review_id: UUID,
        current_user: User,
    ):
        review = self.get_review(review_id)

        if review.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can delete only your own review",
            )

        self.review_repository.delete(review)