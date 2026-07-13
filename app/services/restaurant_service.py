from app.models.restaurant import Restaurant
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.restaurant import RestaurantCreate


class RestaurantService:

    def __init__(
        self,
        repository: RestaurantRepository,
    ):
        self.repository = repository

    def create_restaurant(
        self,
        data: RestaurantCreate,
        owner_id,
    ) -> Restaurant:

        restaurant = Restaurant(
            name=data.name,
            description=data.description,
            address=data.address,
            city=data.city,
            state=data.state,
            pincode=data.pincode,
            owner_id=owner_id,
        )

        return self.repository.create(restaurant)

    def get_all_restaurants(self):
        return self.repository.get_all()

    def get_my_restaurants(
        self,
        owner_id,
    ):
        return self.repository.get_by_owner(owner_id)