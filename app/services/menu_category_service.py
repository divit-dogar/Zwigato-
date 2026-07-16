from uuid import UUID

from fastapi import HTTPException, status

from app.models.menu_category import MenuCategory
from app.models.user import User
from app.repositories.menu_category_repository import MenuCategoryRepository
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.menu_category import (
    MenuCategoryCreate,
    MenuCategoryUpdate,
)


class MenuCategoryService:
    def __init__(
        self,
        category_repository: MenuCategoryRepository,
        restaurant_repository: RestaurantRepository,
    ):
        self.category_repository = category_repository
        self.restaurant_repository = restaurant_repository

    def create(
        self,
        data: MenuCategoryCreate,
        current_user: User,
    ) -> MenuCategory:

        restaurant = self.restaurant_repository.get_by_id(data.restaurant_id)

        if restaurant is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Restaurant not found",
            )

        if (
            current_user.role.value != "ADMIN"
            and restaurant.owner_id != current_user.id
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not allowed to create categories for this restaurant.",
            )

        category = MenuCategory(
            name=data.name,
            description=data.description,
            restaurant_id=data.restaurant_id,
        )

        return self.category_repository.create(category)

    def get_all(self):
        return self.category_repository.get_all()

    def get_by_id(self, category_id: UUID):

        category = self.category_repository.get_by_id(category_id)

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found",
            )

        return category

    def update(
        self,
        category_id: UUID,
        data: MenuCategoryUpdate,
        current_user: User,
    ):

        category = self.get_by_id(category_id)

        restaurant = self.restaurant_repository.get_by_id(
            category.restaurant_id
        )

        if (
            current_user.role.value != "ADMIN"
            and restaurant.owner_id != current_user.id
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied",
            )

        update_data = data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(category, key, value)

        return self.category_repository.update(category)

    def delete(
        self,
        category_id: UUID,
        current_user: User,
    ):

        category = self.get_by_id(category_id)

        restaurant = self.restaurant_repository.get_by_id(
            category.restaurant_id
        )

        if (
            current_user.role.value != "ADMIN"
            and restaurant.owner_id != current_user.id
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied",
            )

        self.category_repository.delete(category)