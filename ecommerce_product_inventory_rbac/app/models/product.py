from sqlalchemy import Column, String, Boolean, Integer, DateTime, CheckConstraint
from uuid import uuid4
from datetime import datetime

from app.core.database import Base

class Product(Base):
    __tablename__="products"
    
    __table_args__= (
        CheckConstraint("quantity>=0", name="check_product_quantity"),
        CheckConstraint("price>0", name="check_product_price")
    )
    
    id=Column(String(36), primary_key=True, index=True, unique=True, default=lambda:str(uuid4()))
    title=Column(String(255), nullable=False)
    description=Column(String, nullable=False)
    quantity=Column(Integer, nullable=False, default=0)
    price=Column(Integer, nullable=False)
    is_active=Column(Boolean, nullable=False, default=False)
    created_at=Column(DateTime, nullable=False, default=datetime.now)
    
   