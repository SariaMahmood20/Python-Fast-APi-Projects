from pydantic import BaseModel
from datetime import datetime
from app.core.constants import Role

class UserResponse(BaseModel):
    id:str
    name:str
    email:str
    role:Role
    created_at:datetime
    
    model_config={
        "from_attributes":True
    }
    
class UserLoginRequest(BaseModel):
    email:str
    password:str


class UserSignupRequest(BaseModel):
    email:str
    password:str
    name:str


class TokenResponse(BaseModel):
    access_token:str
    token_type:str="bearer"
    
