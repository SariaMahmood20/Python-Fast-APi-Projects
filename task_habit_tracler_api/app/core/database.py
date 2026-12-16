from app.core.config import Base, engine
import app.models

def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database link established")