from sqlalchemy.orm import Session
from app.models.tasks import Tasks

class TasksRepository:
    
    def __init__(self, db:Session):
        self.db = db
    
    def get_users_tasks(self, user_id:str)->list[Tasks]:
        return (self.db.query(Tasks)
                .filter(Tasks.user_id == user_id)
                .all())
        
    def add_task(self, task: Tasks)->Tasks:
        self.db.add(task)
        self.db.flush()
        self.db.refresh(task)
        return task

    def get_by_id(self, task_id:str)->Tasks|None:
        return(self.db.query(Tasks)
               .filter(Tasks.id == task_id)
               .first())
    
    def check_task(self, task:Tasks)->Tasks:
        self.db.flush()
        self.db.refresh(task)
        return task

    def update_task(self, task:Tasks)->Tasks:
        self.db.flush()
        self.db.refresh(task)
        return task
    
    def delete_task(self, task: Tasks)->None:
        self.db.delete(task)