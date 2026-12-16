from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class CartResponse(BaseModel):
    id: str
    user_id: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CartAddItemRequest(BaseModel):
    product_id: str = Field(min_length=1)
    quantity: int = Field(default=1, gt=0)

