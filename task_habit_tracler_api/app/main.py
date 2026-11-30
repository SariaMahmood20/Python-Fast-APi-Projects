from fastapi import FastAPI
from app.core.database import init_db
from app.api.routes import api_router

app=FastAPI()

init_db()

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def home():
    return "Welcome to this project"

