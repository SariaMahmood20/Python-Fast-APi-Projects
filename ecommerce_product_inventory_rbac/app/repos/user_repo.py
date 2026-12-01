from app.models import User
from sqlalchemy.orm import Session

class UserRepository:
    def __init__(self, db:Session):
        self.db=db
    
    def create_user(self, user:User)->User:
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return user

    def update_user(self, user: User) -> User:
        self.db.flush()
        self.db.refresh(user)
        return user
    
    def get_by_id(self, id:str)->User|None:
        return self.db.query(User).filter(User.id==id).first()
    
    def get_by_email(self, email:str)->User|None:
        return self.db.query(User).filter(User.email==email).first()
    
    def get_all(self)->list[User]:
        return self.db.query(User).all()
    
    def delete_user(self, user:User)->None:
        self.db.delete(user)
        self.db.flush()
    
        
