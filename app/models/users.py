from app.core.database import Base
from sqlalchemy import (Column, String, DateTime)
from uuid import uuid4
from datetime import datetime

from app.core.constants import Role

class User(Base):
    __tablename__="users"
    
    id=Column(String, primary_key=True, unique=True, index=True, default=lambda:str(uuid4()))
    name=Column(String, nullable=False)
    email=Column(String, nullable=False, unique=True)
    hashed_password=Column(String, nullable=False)
    role=Column(String, nullable=False, default=Role.CUSTOMER.value)
    created_at=Column(DateTime, nullable=False, default=lambda: datetime.now())
    