from uuid import UUID

from fastapi import HTTPException, status

from app.models.menu_item import MenuItem
from app.models.user import User
from app.repositories.menu_category_repository import MenuCategoryRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.menu_item import MenuItemCreate, MenuItemUpdate


class MenuItemService:
    def __init__(
        self,
        item_repository: MenuItemRepository,
        category_repository: MenuCategoryRepository,
        restaurant_repository: RestaurantRepository,
    ):
        self.item_repository = item_repository
        self.category_repository = category_repository
        self.restaurant_repository = restaurant_repository

    def create(
        self,
        data: MenuItemCreate,
        current_user: User,
    ) -> MenuItem:

        category = self.category_repository.get_by_id(data.category_id)

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found",
            )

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

        item = MenuItem(
            name=data.name,
            description=data.description,
            price=data.price,
            image_url=data.image_url,
            is_available=data.is_available,
            is_veg=data.is_veg,
            preparation_time=data.preparation_time,
            category_id=data.category_id,
        )

        return self.item_repository.create(item)

    def get_all(self):
        return self.item_repository.get_all()

    def get_by_id(self, item_id: UUID):

        item = self.item_repository.get_by_id(item_id)

        if item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Menu item not found",
            )

        return item

    def update(
        self,
        item_id: UUID,
        data: MenuItemUpdate,
        current_user: User,
    ):

        item = self.get_by_id(item_id)

        category = self.category_repository.get_by_id(
            item.category_id
        )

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
            setattr(item, key, value)

        return self.item_repository.update(item)

    def delete(
        self,
        item_id: UUID,
        current_user: User,
    ):

        item = self.get_by_id(item_id)

        category = self.category_repository.get_by_id(
            item.category_id
        )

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

        self.item_repository.delete(item)