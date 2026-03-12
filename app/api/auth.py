from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from typing import Annotated

from app.schemas.user import RegisterRequest, LoginResponse, RegisterResponse
from app.schemas.token import Token
from app.services.auth_service import AuthService
from app.core.dependencies import get_db
from app.core.dependencies import OAuth2PasswordRequestForm

auth_router = APIRouter()

@auth_router.post("/register", response_model=RegisterResponse)
def register_user(user_data : RegisterRequest, db : Annotated[ Session ,Depends(get_db)]):
    return AuthService(db).register_user(user_data)


@auth_router.post("/login", response_model=LoginResponse)
def login_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db :Annotated[ Session , Depends(get_db)]):
    return AuthService(db).login_user(form_data) 


@auth_router.post("/refresh", response_model=LoginResponse)
def refresh_token(token : Token, db :Annotated[ Session , Depends(get_db)]):
    return AuthService(db).refresh_token_service(token.token)
