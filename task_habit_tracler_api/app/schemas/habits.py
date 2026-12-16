from pydantic import BaseModel, ConfigDict
from datetime import date, datetime

class HabitsOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:str
    user_id:str
    name:str
    target_days:int
    start_date:date
    end_date:date
    is_archived:bool
    created_at:datetime

class HabitCreate(BaseModel):
    name:str
    target_days:int
    start_date:date
    end_date:date


class HabitUpdate(BaseModel):
    name:str|None=None
    target_days:int|None=None
    start_date:date|None=None
    end_date:date|None=None
    is_archived:bool|None=None
    