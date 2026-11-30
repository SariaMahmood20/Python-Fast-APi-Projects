from pydantic import BaseModel, ConfigDict
from datetime import date, datetime

class HabitLogsOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:str
    habit_id:str
    completed_date:date|None=None
    created_at:datetime

class HabitLogsAdd(BaseModel):
    habit_id:str