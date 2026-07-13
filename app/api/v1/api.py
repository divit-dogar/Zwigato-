from fastapi import APIRouter

from app.api.v1.endpoints import restaurant
from app.api.v1.endpoints import auth


api_router = APIRouter()

api_router.include_router(auth.router)

api_router.include_router(restaurant.router)

api_router.include_router(
    restaurant.router
)