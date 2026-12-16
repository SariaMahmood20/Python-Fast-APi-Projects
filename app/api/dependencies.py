from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models import User
from app.repos import users_repo
from app.core.security import decode_access_token
from app.core.constants import Role

bearer_scheme=HTTPBearer()


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(
    credentials:HTTPAuthorizationCredentials=Depends(bearer_scheme),
    db:Session=Depends(get_db)
)->User:
    try:
        payload=decode_access_token(credentials.credentials)
        user_id=payload.get('sub')
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token"
            )
    except jwt.InvalidTokenError:
        raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token"
            )
    user=users_repo.UserRepository(db).get_by_id(user_id)
    if not user:
        raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token"
            )
    return user

def required_admin(current_user:User=Depends(get_current_user))->User:
    if current_user.role==Role.ADMIN:
        return current_user
    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions"
        )
    