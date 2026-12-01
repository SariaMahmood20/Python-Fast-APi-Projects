from sqlalchemy import (Column, String, DateTime)
from uuid import uuid4
from datetime import datetime

from app.core.database import Base
from app.core.enums import UserRole

class User(Base):
    __tablename__="users"
    
    id=Column(String, primary_key=True, index=True, nullable=False, default=lambda:str(uuid4()))
    name=Column(String, nullable=False)
    email=Column(String, nullable=False, unique=True, index=True)
    hashed_password=Column(String, nullable=False)
    role=Column(String, nullable=False, default=UserRole.USER.value)
    created_at=Column(DateTime, nullable=False, default=datetime.now)