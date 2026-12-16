from app.core.database import Base
from sqlalchemy import (Column, String, DateTime, ForeignKey, Integer, UniqueConstraint) 
from datetime import datetime
from uuid import uuid4

class CartItems(Base):
    __tablename__="cart_items"
    
    __table_args__ = (UniqueConstraint("cart_id", "product_id"),)
    
    
    id=Column(String, primary_key=True, index=True, unique=True, default=lambda:str(uuid4()))
    cart_id=Column(String, ForeignKey("carts.id"), index=True)
    product_id=Column(String, ForeignKey("products.id"), index=True)
    quantity=Column(Integer, nullable=False, default=1)
    created_at=Column(DateTime, nullable=False, default=lambda:datetime.now())