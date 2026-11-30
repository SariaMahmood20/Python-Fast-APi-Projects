from fastapi import FastAPI
from app.core.database import init_db

app=FastAPI()

init_db()

@app.get("/")
def home():
    return "Welcome to this project"