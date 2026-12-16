from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.routes import api_router
from app.core.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app=FastAPI(lifespan=lifespan)
app.include_router(api_router)

@app.get("/")
def home():
    return "Suna chankanay agya wapis?"