from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.api.dependencies import get_db, get_current_user
from app.repos import HabitLogsRepository, HabitRepository
from app.models import HabitLogs, Habits, Users
from app.schemas import HabitLogsOut, HabitLogsAdd, HabitCreate, HabitUpdate, HabitsOut
from datetime import date

router = APIRouter(prefix="/habits", tags=["Habit Logs"])

@router.get("/", response_model=list[HabitsOut])
def get_habits(current_user:Users=Depends(get_current_user), db:Session=Depends(get_db))->list[HabitsOut]:
    """Get user Habits"""
    habits_repo = HabitRepository(db)
    return habits_repo.get_user_habits(user_id=current_user.id)

@router.get("/{habit_id}", response_model=HabitsOut)
def get_habit_by_id(habit_id:str, current_user:Users=Depends(get_current_user), db:Session=Depends(get_db))->HabitsOut:
    """Get Habits Of User"""
    habits_repo=HabitRepository(db)
    habit=habits_repo.get_by_id(id=habit_id)
    if not habit or habit.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Habit not found")
    return habit

@router.post("/", response_model=HabitsOut)
def add_habit(habit_data:HabitCreate, current_user:Users=Depends(get_current_user), db:Session=Depends(get_db)):
    """Make a new habit"""
    habits_repo = HabitRepository(db)
    new_habit=Habits(**habit_data.model_dump(), user_id=current_user.id)
    habits_repo.add_habit(habit=new_habit)
    db.commit()
    db.refresh(new_habit)
    return new_habit

@router.patch("/{habit_id}", response_model=HabitsOut)
def update_habit(habit_id:str, habit_data:HabitUpdate, current_user:Users=Depends(get_current_user), db:Session=Depends(get_db))->HabitsOut:
    """Patch Update the Habit"""
    habits_repo=HabitRepository(db)
    habit=habits_repo.get_by_id(id=habit_id)
    if not habit or habit.user_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Habit not found")
    for key, value in habit_data.model_dump(exclude_unset=True).items():
        setattr(habit, key, value)
    habits_repo.update_habit(habit)
    db.commit()
    db.refresh(habit)
    return habit

@router.delete("/{habit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_habit(habit_id:str, current_user:Users=Depends(get_current_user), db:Session=Depends(get_db))->None:
    """Delete Habit"""
    habits_repo=HabitRepository(db)
    habit=habits_repo.get_by_id(id=habit_id)
    if not habit or current_user.id != habit.user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Habit Not Found")
    habit=habits_repo.delete_habit(habit)
    db.commit()
    
@router.get("/{habit_id}/logs", response_model=list[HabitLogsOut])
def get_habit_logs(habit_id:str, current_user:Users=Depends(get_current_user), db:Session=Depends(get_db))->list[HabitLogsOut]:
    """Get Habit Logs"""
    habit_repo=HabitRepository(db)
    habit=habit_repo.get_by_id(id=habit_id)
    if not habit or habit.user_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Habit Not Found")
    habit_logs_repo=HabitLogsRepository(db)
    logs=habit_logs_repo.get_logs(habit_id=habit_id)
    return logs

@router.post("/{habit_id}/logs", response_model=HabitLogsOut)
def add_log(habit_id:str, log_data:HabitLogsAdd,  current_user:Users=Depends(get_current_user), db:Session=Depends(get_db)):
    habit_repo=HabitRepository(db)
    habit=habit_repo.get_by_id(id=habit_id)
    if not habit or habit.user_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Habit Not Found")
    habit_logs_repo=HabitLogsRepository(db)
    new_log=HabitLogs(**log_data.model_dump(exclude={"habit_id"}), habit_id=habit_id, completed_date=date.today())
    habit_logs_repo.add_log(log=new_log)
    db.commit()
    db.refresh(new_log)
    return new_log
    