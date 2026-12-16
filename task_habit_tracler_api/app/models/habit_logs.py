from app.core.config import Base
from sqlalchemy import (Column, ForeignKey, String, Date, DateTime)
from uuid import uuid4
from datetime import datetime

class HabitLogs(Base):
    __tablename__="habit_logs"
    
    id=Column(String, primary_key=True, index=True, default=lambda:str(uuid4()))
    habit_id=Column(String, ForeignKey("habits.id"), index=True)
    completed_date=Column(Date, nullable=False)
    created_at=Column(DateTime, nullable=False, default=lambda: datetime.now())