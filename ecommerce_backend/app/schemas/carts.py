from pydantic import BaseModel
from datetime import datetime
from app.schemas.cart_items import CartItemResponse

class CartResponse(BaseModel):
    id:str
    user_id:str
    created_at:datetime
    updated_at:datetime|None
    cart_items: list[CartItemResponse]
    model_config={
        "from_attributes":True
    }
    
