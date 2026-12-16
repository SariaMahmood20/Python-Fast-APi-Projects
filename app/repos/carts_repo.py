from __future__ import annotations

from sqlalchemy.orm import Session
from app.models import CartItems, Carts

class CartRepository:
    
    def __init__(self, db:Session):
        self.db=db
        
    def get_user_cart(self, user_id:str)->Carts|None:
        return (self.db.query(Carts).filter(Carts.user_id==user_id).first())

    def get_cart_by_id(self, cart_id:str)->Carts|None:
        return (self.db.query(Carts).filter(Carts.id==cart_id).first())
    
    def get_all_carts(self)->list[Carts]:
        return (self.db.query(Carts).all())
    
    def create_cart(self, cart:Carts)->Carts:
        db=self.db
        db.add(cart)
        db.flush()
        db.refresh(cart)
        return cart

    def update_cart(self, cart:Carts)->Carts:
        self.db.flush()
        self.db.refresh(cart)
        return cart

    def delete_cart(self, cart:Carts):
        self.db.delete(cart)
    
    def get_cart_items(self, cart_id:str)->list[CartItems]:
        return (self.db.query(CartItems).filter(CartItems.cart_id==cart_id).all())

    def get_cart_item_by_id(self, cart_item_id:str)->CartItems|None:
        return (self.db.query(CartItems).filter(CartItems.id==cart_item_id).first())
    
    def get_cart_item_by_cart_and_product(self, cart_id:str, product_id:str)->CartItems|None:
        return (self.db.query(CartItems).filter(CartItems.cart_id==cart_id, CartItems.product_id==product_id).first())
    
    def add_cart_item(self, cart_item:CartItems)->CartItems:
        db=self.db
        db.add(cart_item)
        db.flush()
        db.refresh(cart_item)
        return cart_item
    
    def update_cart_item(self, cart_item:CartItems)->CartItems:
        self.db.flush()
        self.db.refresh(cart_item)
        return cart_item
    
    def delete_cart_item(self, cart_item:CartItems):
        self.db.delete(cart_item)