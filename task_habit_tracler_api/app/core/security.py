from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash

from app.core.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

password_hash = PasswordHash.recommended()

def hash_password(password:str)->str:
    """Hash a plain password"""
    return password_hash.hash(password)


def verify_password(plain_password:str, hashed_password:str)->bool:
    """Verify a password against it's stored hash"""
    return password_hash.verify(plain_password, hashed_password)


def create_access_token(subject:str, expires_delta:timedelta | None=None)->str:
    """Create a JWT Access Token"""
    expire = datetime.now(timezone.utc)+(expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    
    payload = {
        "sub": subject,
        "exp": expire
    }
    
    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM   
    )
    
    
def decode_access_token(token:str)->str:
    """Decode and validate the JWT access token"""
    return jwt.decode(
        token, 
        SECRET_KEY, 
        algorithms=[ALGORITHM]
    )