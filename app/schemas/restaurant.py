from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class RestaurantCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    description: str = Field(..., max_length=500)
    address: str
    city: str
    state: str
    pincode: str


class RestaurantResponse(BaseModel):
    id: UUID
    name: str
    description: str
    address: str
    city: str
    state: str
    pincode: str
    image_url: str | None
    is_open: bool

    model_config = ConfigDict(from_attributes=True)


class RestaurantListResponse(RestaurantResponse):
    pass