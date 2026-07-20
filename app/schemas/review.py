from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict


class ReviewCreate(BaseModel):
    restaurant_id: UUID
    rating: int = Field(ge=1, le=5)
    comment: str = Field(min_length=1, max_length=500)


class ReviewUpdate(BaseModel):
    rating: int | None = Field(default=None, ge=1, le=5)
    comment: str | None = Field(default=None, min_length=1, max_length=500)


class ReviewResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    restaurant_id: UUID
    rating: int
    comment: str
    created_at: datetime
    updated_at: datetime