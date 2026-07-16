from uuid import UUID

from fastapi import HTTPException, status

from app.models.restaurant import Restaurant
from app.models.user import User
from app.repositories.order_repository import OrderRepository
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.restaurant import (
    RestaurantCreate,
    RestaurantUpdate,
)


class RestaurantService:
    def __init__(
        self,
        repository: RestaurantRepository,
        order_repository: OrderRepository | None = None,
    ):
        self.repository = repository
        self.order_repository = order_repository

   
    # Create Restaurant
    
    def create(
        self,
        data: RestaurantCreate,
        owner: User,
    ) -> Restaurant:

        restaurant = Restaurant(
            name=data.name,
            description=data.description,
            address=data.address,
            city=data.city,
            state=data.state,
            pincode=data.pincode,
            image_url=data.image_url,
            owner_id=owner.id,
        )

        return self.repository.create(restaurant)

    
    # Get All Restaurants
   
    def get_all(self) -> list[Restaurant]:
        return self.repository.get_all()

    
    # Get Restaurant By ID
   
    def get_by_id(
        self,
        restaurant_id: UUID,
    ) -> Restaurant:

        restaurant = self.repository.get_by_id(restaurant_id)

        if restaurant is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Restaurant not found",
            )

        return restaurant

    # Get Restaurant of Logged-in Owner
   
    def get_my_restaurant(
        self,
        owner: User,
    ) -> Restaurant:

        restaurant = self.repository.get_by_owner(owner.id)

        if restaurant is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Restaurant not found",
            )

        return restaurant

    
    # Dashboard
    
    def get_dashboard(
        self,
        owner: User,
    ):

        restaurant = self.get_my_restaurant(owner)

        total_orders = 0

        if self.order_repository:
            orders = self.order_repository.get_restaurant_orders(
                restaurant.id
            )
            total_orders = len(orders)

        return {
            "restaurant_id": restaurant.id,
            "restaurant_name": restaurant.name,
            "is_open": restaurant.is_open,
            "total_orders": total_orders,
        }

    
    # Restaurant Orders
   
    def get_orders(
        self,
        owner: User,
    ):

        if self.order_repository is None:
            raise HTTPException(
                status_code=500,
                detail="OrderRepository not configured",
            )

        restaurant = self.get_my_restaurant(owner)

        return self.order_repository.get_restaurant_orders(
            restaurant.id
        )

   
    # Update Restaurant
   
    def update(
        self,
        restaurant_id: UUID,
        data: RestaurantUpdate,
        current_user: User,
    ) -> Restaurant:

        restaurant = self.get_by_id(restaurant_id)

        if restaurant.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only update your own restaurant",
            )

        update_data = data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(restaurant, key, value)

        return self.repository.update(restaurant)

    
    # Delete Restaurant
    
    def delete(
        self,
        restaurant_id: UUID,
        current_user: User,
    ) -> None:

        restaurant = self.get_by_id(restaurant_id)

        if restaurant.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only delete your own restaurant",
            )

        self.repository.delete(restaurant)