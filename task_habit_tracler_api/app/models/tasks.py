from app.core.config import Base
from sqlalchemy import (Column, String, ForeignKey, Date, DateTime, Boolean)
from uuid import uuid4
from datetime import datetime

class Tasks(Base):
    __tablename__="tasks"
    
    id=Column(String, primary_key=True, index=True, default=lambda:str(uuid4()))
    user_id=Column(String, ForeignKey("users.id"), nullable=False, index=True)
    title=Column(String, nullable=False)
    description=Column(String, nullable=True)
    is_done=Column(Boolean, default=False, index=True)
    deadline=Column(Date, nullable=False)
    created_at=Column(DateTime, nullable=False, default=lambda:datetime.now())
    
    