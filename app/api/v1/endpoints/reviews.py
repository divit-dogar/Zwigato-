from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_customer
from app.db.session import get_db
from app.models.user import User
from app.repositories.restaurant_repository import RestaurantRepository
from app.repositories.review_repository import ReviewRepository
from app.schemas.review import (
    ReviewCreate,
    ReviewResponse,
    ReviewUpdate,
)
from app.services.review_service import ReviewService

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"],
)


def get_review_service(db: Session) -> ReviewService:
    return ReviewService(
        review_repository=ReviewRepository(db),
        restaurant_repository=RestaurantRepository(db),
    )


@router.post(
    "",
    response_model=ReviewResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_review(
    data: ReviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_customer),
):
    service = get_review_service(db)
    return service.create_review(data, current_user)


@router.get(
    "/restaurant/{restaurant_id}",
    response_model=list[ReviewResponse],
)
def get_restaurant_reviews(
    restaurant_id: UUID,
    db: Session = Depends(get_db),
):
    service = get_review_service(db)
    return service.get_restaurant_reviews(restaurant_id)


@router.get(
    "/me",
    response_model=list[ReviewResponse],
)
def get_my_reviews(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_customer),
):
    service = get_review_service(db)
    return service.get_my_reviews(current_user)


@router.put(
    "/{review_id}",
    response_model=ReviewResponse,
)
def update_review(
    review_id: UUID,
    data: ReviewUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_customer),
):
    service = get_review_service(db)
    return service.update_review(
        review_id,
        data,
        current_user,
    )


@router.delete(
    "/{review_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_review(
    review_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_customer),
):
    service = get_review_service(db)
    service.delete_review(review_id, current_user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)