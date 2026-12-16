from pydantic import BaseModel

from datetime import datetime

class ProductsResponse(BaseModel):
    id:str
    title:str
    description:str|None
    price:float
    quantity:int
    is_active:bool
    created_at:datetime
    
    model_config={
        "from_attributes":True
    }
    
    
class ProductCreateRequest(BaseModel):
    title:str
    description:str|None=None
    price:float
    quantity:int
    is_active:bool=True
    
class ProductUpdateRequest(BaseModel):
    title:str|None=None
    description:str|None=None
    price:float|None=None
    quantity:int|None=None
    is_active:bool|None=None

class DeleteProduct(BaseModel):
    id:str