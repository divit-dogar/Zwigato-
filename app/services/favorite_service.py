from uuid import UUID

from fastapi import HTTPException, status

from app.models.favorite import Favorite
from app.models.user import User
from app.repositories.favorite_repository import FavoriteRepository
from app.repositories.restaurant_repository import RestaurantRepository


class FavoriteService:
    def __init__(
        self,
        favorite_repository: FavoriteRepository,
        restaurant_repository: RestaurantRepository,
    ):
        self.favorite_repository = favorite_repository
        self.restaurant_repository = restaurant_repository

    def add_favorite(
        self,
        restaurant_id: UUID,
        current_user: User,
    ) -> Favorite:

        restaurant = self.restaurant_repository.get_by_id(restaurant_id)

        if restaurant is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Restaurant not found",
            )

        existing = self.favorite_repository.get(
            current_user.id,
            restaurant_id,
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Restaurant already added to favorites",
            )

        favorite = Favorite(
            user_id=current_user.id,
            restaurant_id=restaurant_id,
        )

        return self.favorite_repository.create(favorite)

    def get_my_favorites(
        self,
        current_user: User,
    ):
        return self.favorite_repository.get_user_favorites(
            current_user.id,
        )

    def remove_favorite(
        self,
        restaurant_id: UUID,
        current_user: User,
    ):

        favorite = self.favorite_repository.get(
            current_user.id,
            restaurant_id,
        )

        if favorite is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Favorite not found",
            )

        self.favorite_repository.delete(favorite)