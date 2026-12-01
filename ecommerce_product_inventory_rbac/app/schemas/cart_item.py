from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class CartItemResponse(BaseModel):
    id: str
    cart_id: str
    product_id: str
    quantity: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CartItemUpdateQuantityRequest(BaseModel):
    product_id: str = Field(min_length=1)
    quantity: int = Field(gt=0)
