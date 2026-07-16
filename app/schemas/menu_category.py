from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class MenuCategoryBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)


class MenuCategoryCreate(MenuCategoryBase):
    restaurant_id: UUID


class MenuCategoryUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)


class MenuCategoryResponse(MenuCategoryBase):
    id: UUID
    restaurant_id: UUID

    model_config = ConfigDict(from_attributes=True)


class MenuCategoryListResponse(MenuCategoryResponse):
    pass