from dotenv import load_dotenv
from os import getenv

load_dotenv()

DATABASE_URL=getenv("DATABASE_URL")
SECRET_KEY= getenv("SECRET_KEY")
ALGORITHM= getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES= int(getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

