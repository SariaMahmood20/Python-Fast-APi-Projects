from __future__ import annotations

from datetime import datetime, timezone, timedelta
import jwt
from pwdlib import PasswordHash

from app.core.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

password_hash=PasswordHash.recommended()

def hash_password(password:str)->str:
    return password_hash.hash(password=password)

def verify_password(plain_password:str, hashed_password:str)->bool:
    return password_hash.verify(plain_password, hashed_password)

def create_access_token(subject:str, expires_delta:timedelta|None=None)->str:
    expire=datetime.now(timezone.utc)+(expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    payload={
        "sub":subject,
        "exp":expire
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token:str)->str:
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

    