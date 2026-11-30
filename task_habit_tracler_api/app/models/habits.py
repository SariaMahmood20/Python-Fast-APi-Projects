from app.core.config import Base
from sqlalchemy import (Column, ForeignKey, Integer, String, Date, DateTime, Boolean)
from uuid import uuid4
from datetime import datetime

class Habits(Base):
    __tablename__="habits"
    
    id=Column(String, primary_key=True, index=True, default=lambda:str(uuid4()))
    user_id=Column(String, ForeignKey("users.id"), index=True)
    name=Column(String, nullable=False)
    target_days=Column(Integer, nullable=False)
    start_date=Column(Date, nullable=False)
    end_date=Column(Date, nullable=False)
    is_archived=Column(Boolean, default=False)
    created_at=Column(DateTime, nullable=False, default=lambda:datetime.now())