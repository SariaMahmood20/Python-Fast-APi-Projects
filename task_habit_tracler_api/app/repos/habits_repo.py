from sqlalchemy.orm import Session
from app.models.habits import Habits

class HabitRepository:
    
    def __init__(self, db:Session):
        self.db=db
    
    def get_user_habits(self, user_id:str)->list[Habits]:
        return (self.db.query(Habits)
                .filter(Habits.user_id == user_id)
                .all())
    
    def add_habit(self, habit:Habits)->Habits:
        self.db.add(habit)
        self.db.flush()
        self.db.refresh(habit)
        return habit
    
    def get_by_id(self, id:str)->Habits|None:
        return(self.db.query(Habits)
               .filter(Habits.id == id)
               .first())
    
    def update_habit(self, habit:Habits)->Habits:
        self.db.flush()
        self.db.refresh(habit)
        return habit

    def delete_habit(self, habit:Habits)->None:
        self.db.delete(habit)
        