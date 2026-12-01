from fastapi import FastAPI
from app.core.database import init_db

app=FastAPI()

init_db()

@app.get("/")
def welcome():
    return "Welcome to the fastapi project"