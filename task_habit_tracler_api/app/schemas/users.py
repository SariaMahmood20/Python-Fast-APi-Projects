from pydantic import BaseModel, ConfigDict
from datetime import datetime

class UsersOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    email: str
    created_at:datetime

class UserLogin(BaseModel):
    email:str
    password:str

class UserRegister(BaseModel):
    name:str
    email:str
    password:str

class UserUpdate(BaseModel):
    name:str