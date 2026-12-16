from fastapi import APIRouter
from app.api.router import auth, habit_logs, tasks

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(tasks.router)
api_router.include_router(habit_logs.router)
