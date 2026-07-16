from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class MenuItemBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    description: str | None = None
    price: float = Field(..., gt=0)
    image_url: str | None = None
    is_available: bool = True
    is_veg: bool = True
    preparation_time: int = Field(..., ge=1)
    category_id: UUID


class MenuItemCreate(MenuItemBase):
    pass


class MenuItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    description: str | None = None
    price: float | None = Field(default=None, gt=0)
    image_url: str | None = None
    is_available: bool | None = None
    is_veg: bool | None = None
    preparation_time: int | None = Field(default=None, ge=1)


class MenuItemResponse(MenuItemBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)


class MenuItemListResponse(MenuItemResponse):
    pass