from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
from app.core.config import DATABASE_URL

engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(bind=engine, autoflush=False)
Base=declarative_base()

def init_db():
    import app.models
    Base.metadata.create_all(bind=engine)
    print("Database link established")