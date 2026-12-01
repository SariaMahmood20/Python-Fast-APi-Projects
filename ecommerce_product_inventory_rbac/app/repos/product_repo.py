from sqlalchemy.orm import Session

from app.models import Product

class ProductRepository:
    def __init__(self, db:Session):
        self.db=db
        
    def create_product(self, product:Product)->Product:
        self.db.add(product)
        self.db.flush()
        self.db.refresh(product)
        return product
    
    def update_product(self, product:Product)->Product:
        self.db.flush()
        self.db.refresh(product)
        return product
    
    def get_products(self, skip: int = 0, limit: int = 100, active_only: bool = False) -> list[Product]:
        query = self.db.query(Product)
        if active_only:
            query = query.filter(Product.is_active.is_(True))
        return query.offset(skip).limit(limit).all()
    
    def get_product_by_id(self, id:str)->Product|None:
        return self.db.query(Product).filter(Product.id==id).first()
    
    def delete_product(self, product:Product)->None:
        self.db.delete(product)
        self.db.flush()