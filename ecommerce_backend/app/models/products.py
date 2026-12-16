from app.core.database import Base
from sqlalchemy import (Column, String, DateTime, Boolean, Numeric, Integer)
from datetime import datetime
from uuid import uuid4

class Products(Base):
    __tablename__="products"
    
    id=Column(String, primary_key=True, index=True, nullable=False, unique=True, default=lambda:str(uuid4()))
    title=Column(String, nullable=False)
    description=Column(String, nullable=True)
    price=Column(Numeric, nullable=False)
    quantity=Column(Integer, nullable=False, default=0)
    is_active=Column(Boolean, nullable=False, default=False)
    created_at=Column(DateTime, nullable=False, default=lambda:datetime.now())