from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, get_db, required_admin
from app.repos import users_repo
from app.core.constants import Role
from app.models import User
from app.schemas import TokenResponse, UserLoginRequest, UserResponse, UserSignupRequest
from app.core.security import hash_password, verify_password, create_access_token

router=APIRouter(prefix="/auth",tags=["Authentication"])

@router.post("/login", response_model=TokenResponse)
def login_user(user_data:UserLoginRequest, db:Session=Depends(get_db)):
    user_repo=users_repo.UserRepository(db)
    user=user_repo.get_by_email(email=user_data.email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )
    correct_password=verify_password(user_data.password, user.hashed_password)
    if not correct_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )
    access_token=create_access_token(user.id)
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/sign-up", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def signup_user(user_data:UserSignupRequest, db:Session=Depends(get_db)):
    user_repo=users_repo.UserRepository(db)
    user=user_repo.get_by_email(email=user_data.email)
    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )
    user_data.password=hash_password(password=user_data.password)
    new_user=User()
    new_user.name=user_data.name
    new_user.email=user_data.email
    new_user.hashed_password=user_data.password
    user_repo.create_user(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/sign-up-admin", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def signup_admin(
    user_data:UserSignupRequest,
    admin:User=Depends(required_admin),
    db:Session=Depends(get_db),
):
    user_repo=users_repo.UserRepository(db)
    user=user_repo.get_by_email(email=user_data.email)
    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )
    new_user=User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hash_password(password=user_data.password),
        role=Role.ADMIN.value,
    )
    user_repo.create_user(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/me", response_model=UserResponse)
def get_me(current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    return current_user