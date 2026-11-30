from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.dependencies import get_db
from app.repos import UserRepository
from app.models import Users
from app.core.security import hash_password, verify_password, create_access_token, decode_access_token
from app.schemas import UsersOut, UserRegister, UserLogin, UserUpdate

router = APIRouter(prefix="/auth", tags=[ "Auth"])



@router.post("/login")
def login_user(user_data:UserLogin, db:Session=Depends(get_db))->str:
    user_repo = UserRepository(db)
    """Authenticate a user and return an access token"""
    
    user = user_repo.get_by_email(user_data.email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    correct_password= verify_password(plain_password=user_data.password, hashed_password=user.hashed_password)
    
    if not correct_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
            
    access_token = create_access_token(str(user.id))
    return access_token


@router.post("/register", response_model=UsersOut)
def register_user(user_data:UserRegister, db:Session=Depends(get_db))->UsersOut:
    user_repo = UserRepository(db)
    """Check if user of this email already exists"""
    user = user_repo.get_by_email(user_data.email)
    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This email already exists"
        )
    user_data.password = hash_password(user_data.password)
    new_user = Users()
    new_user.name = user_data.name
    new_user.email = user_data.email
    new_user.hashed_password = user_data.password
    user_repo.create(user=new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
        
    
@router.get("/me", response_model=UsersOut)
def get_me(access_token:str, db:Session=Depends(get_db))->UsersOut:
    """Get User"""
    user_repo = UserRepository(db)
    payload=decode_access_token(access_token)
    user_id=payload.get("sub")
    user = user_repo.get_by_id(user_id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user