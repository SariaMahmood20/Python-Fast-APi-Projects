from app.core.config import Base
from sqlalchemy import (Column, String, DateTime)
from uuid import uuid4
from datetime import datetime

class Users(Base):
    __tablename__="users"
    
    id=Column(String, index=True, primary_key=True, default=lambda: str(uuid4()))
    name=Column(String, nullable=False)
    email=Column(String, unique=True, nullable=False)
    hashed_password=Column(String, nullable=False)
    created_at=Column(DateTime, nullable=False, default=lambda:datetime.now())