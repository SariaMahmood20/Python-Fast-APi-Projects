from __future__ import annotations

from sqlalchemy.orm import Session
from app.models import User

class UserRepository:
    
    def __init__(self ,db:Session):
        self.db=db
    
    def get_by_email(self, email:str)->User|None:
        return (self.db.query(User).filter(User.email==email).first())
    
    def get_by_id(self, id:str)->User|None:
        return (self.db.query(User).filter(User.id==id).first())
    
    def get_all(self):
        return (self.db.query(User).all())
    
    def delete_user(self, user:User):
        self.db.delete(user)
        
    def create_user(self, user:User)->User:
        db=self.db
        db.add(user)
        db.flush()
        db.refresh(user)
        return user