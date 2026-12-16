from sqlalchemy.orm import Session
from app.models.habit_logs import HabitLogs

class HabitLogsRepository:
    
    def __init__(self, db:Session):
        self.db=db
    
    def get_logs(self, habit_id:str)->list[HabitLogs]:
        return( self.db.query(HabitLogs)
               .filter(HabitLogs.habit_id == habit_id)
               .all())
    
    def get_log_by_id(self, log_id:str)->HabitLogs|None:
        return(self.db.query(HabitLogs)
               .filter(HabitLogs.id == log_id)
               .first())
        
    def add_log(self, log:HabitLogs)->HabitLogs:
        self.db.add(log)
        self.db.flush()
        self.db.refresh(log)
        return log