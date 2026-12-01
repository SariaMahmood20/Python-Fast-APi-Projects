from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ProductResponse(BaseModel):
    id: str
    title: str
    description: str
    quantity: int
    price: int
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ProductAddRequest(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    quantity: int = Field(ge=0)
    price: int = Field(gt=0)
    is_active: bool = False


class ProductUpdateRequest(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, min_length=1)
    quantity: int | None = Field(default=None, ge=0)
    price: int | None = Field(default=None, gt=0)
    is_active: bool | None = None
