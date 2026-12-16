from __future__ import annotations

from sqlalchemy.orm import Session

from app.models import Products

class ProductRepository:
    
    def __init__(self, db:Session):
        self.db=db
    
    def get_products(self)->list[Products]:
        return (self.db.query(Products).all())
    
    def get_product_by_id(self, id:str)->Products|None:
        return (self.db.query(Products).filter(Products.id==id).first())

    def add_product(self, product:Products)->Products:
        db=self.db
        db.add(product)
        db.flush()
        db.refresh(product)
        return product

    def update_product(self, product:Products)->Products:
        self.db.flush()
        self.db.refresh(product)
        return product

    def delete_product(self, product:Products):
        self.db.delete(product)