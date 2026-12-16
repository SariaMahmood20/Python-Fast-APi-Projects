from app.core.database import Base
from sqlalchemy import (Column, String, DateTime, ForeignKey, Numeric)
from datetime import datetime
from uuid import uuid4

class Carts(Base):
    __tablename__="carts"
    
    id=Column(String, primary_key=True, nullable=False, index=True, unique=True, default=lambda:str(uuid4()))
    user_id=Column(String, ForeignKey("users.id"), nullable=False, unique=True, index=True)
    created_at=Column(DateTime, nullable=False, default=lambda:datetime.now())
    updated_at=Column(DateTime, nullable=True,)
    