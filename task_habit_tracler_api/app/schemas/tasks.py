from pydantic import BaseModel, ConfigDict
from datetime import datetime, date

class TasksOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:str
    user_id:str
    title:str
    description:str|None=None
    is_done:bool
    deadline:date
    created_at:datetime
    
class TaskCreate(BaseModel):
    title:str
    description:str
    deadline:date
    
class TaskUpdate(BaseModel):
    title:str|None=None
    description:str|None=None
    deadline:date|None=None
    
class TaskCheck(BaseModel):
    is_done:bool