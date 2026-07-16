from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class RestaurantCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    description: str = Field(..., min_length=10, max_length=500)
    address: str
    city: str
    state: str
    pincode: str
    image_url: str | None = None


class RestaurantUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    description: str | None = Field(default=None, min_length=10, max_length=500)
    address: str | None = None
    city: str | None = None
    state: str | None = None
    pincode: str | None = None
    image_url: str | None = None
    is_open: bool | None = None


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
    owner_id: UUID

    model_config = ConfigDict(from_attributes=True)


class RestaurantListResponse(RestaurantResponse):
    pass