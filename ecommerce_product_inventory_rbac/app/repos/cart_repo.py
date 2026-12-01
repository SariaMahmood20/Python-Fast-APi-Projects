from sqlalchemy.orm import Session

from app.models import Cart, CartItem

class CartRepository:
    def __init__(self, db:Session):
        self.db=db
        
    def get_cart(self, id:str)->Cart|None:
        return self.db.query(Cart).filter(Cart.id==id).first()

    def get_cart_by_user_id(self, user_id: str) -> Cart | None:
        return self.db.query(Cart).filter(Cart.user_id == user_id).first()
        
    def create_cart(self, cart:Cart)->Cart:
        self.db.add(cart)
        self.db.flush()
        self.db.refresh(cart)
        return cart
    
    def update_cart(self, cart:Cart)->Cart:
        self.db.flush()
        self.db.refresh(cart)
        return cart
    
    def delete_cart(self, cart:Cart)->None:
        self.db.delete(cart)
        self.db.flush()
        
    
    def add_cart_item(self, cart_item:CartItem)->CartItem:
        self.db.add(cart_item)
        self.db.flush()
        self.db.refresh(cart_item)
        return cart_item
    
    def update_cart_item(self, cart_item:CartItem)->CartItem:
        self.db.flush()
        self.db.refresh(cart_item)
        return cart_item
    
    def get_items_by_cart_id(self, cart_id:str)->list[CartItem]:
        return self.db.query(CartItem).filter(CartItem.cart_id==cart_id).all()

    def get_item_by_cart_and_product(self, cart_id: str, product_id: str) -> CartItem | None:
        return (
            self.db.query(CartItem)
            .filter(CartItem.cart_id == cart_id, CartItem.product_id == product_id)
            .first()
        )
    
    def remove_cart_item(self, cart_item:CartItem) -> None:
        self.db.delete(cart_item)
        self.db.flush()

    def clear_cart(self, cart_id: str) -> None:
        self.db.query(CartItem).filter(CartItem.cart_id == cart_id).delete()
        self.db.flush()
        
    def get_item_by_id(self, id:str)->CartItem|None:
        return self.db.query(CartItem).filter(CartItem.id==id).first()