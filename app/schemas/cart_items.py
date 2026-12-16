from pydantic import BaseModel

from datetime import datetime 

class CartItemResponse(BaseModel):
        id:str
        cart_id:str
        product_id:str
        quantity:int
        created_at:datetime
        
        model_config={
            "from_attributes":True
        }
    
class CartItemCreateRequest(BaseModel):
    product_id:str
    quantity:int=1
    
class CartItemUpdateRequest(BaseModel):
    quantity:int