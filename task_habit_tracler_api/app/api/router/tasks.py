from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.dependencies import get_db, get_current_user
from app.repos import TasksRepository
from app.models import Tasks, Users
from app.schemas import TaskUpdate, TaskCheck, TaskCreate, TasksOut

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.get("/", response_model=list[TasksOut])
def get_tasks(current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)) -> list[TasksOut]:
    """Get the current user's tasks"""
    tasks_repo = TasksRepository(db)
    return tasks_repo.get_users_tasks(user_id=current_user.id)


@router.get("/{task_id}", response_model=TasksOut)
def get_task_by_id(task_id: str, current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)) -> TasksOut:
    """Get Task By Id"""
    tasks_repo = TasksRepository(db)
    task = tasks_repo.get_by_id(task_id=task_id)
    if not task or task.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.post("/", response_model=TasksOut, status_code=status.HTTP_201_CREATED)
def add_task(task_data: TaskCreate, current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)) -> TasksOut:
    """Create a new task"""
    tasks_repo = TasksRepository(db)
    new_task = Tasks(**task_data.model_dump(), user_id=current_user.id)
    tasks_repo.add_task(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


@router.patch("/{task_id}", response_model=TasksOut)
def update_task(task_id: str, task_data: TaskUpdate, current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)) -> TasksOut:
    """Update the task"""
    tasks_repo = TasksRepository(db)
    task = tasks_repo.get_by_id(task_id=task_id)
    if not task or task.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    for key, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, key, value)
    tasks_repo.update_task(task)
    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str, current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)) -> None:
    """Delete task"""
    tasks_repo = TasksRepository(db)
    task = tasks_repo.get_by_id(task_id=task_id)
    if not task or task.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    tasks_repo.delete_task(task=task)
    db.commit()