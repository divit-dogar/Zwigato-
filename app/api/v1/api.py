from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    cart,
    menu_categories,
    menu_items,
    orders,
    dashboard,
    restaurant_orders,
    restaurant_dashboard,
    reviews,
    restaurants,
    favorites,
    notifications,
)

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(restaurants.router)
api_router.include_router(menu_categories.router)
api_router.include_router(menu_items.router)
api_router.include_router(cart.router)
api_router.include_router(orders.router)
api_router.include_router(restaurant_dashboard.router)
api_router.include_router(dashboard.router)
api_router.include_router(restaurant_orders.router)
api_router.include_router(reviews.router)
api_router.include_router(favorites.router)
api_router.include_router(notifications.router)