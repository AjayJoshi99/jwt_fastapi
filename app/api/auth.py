from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import Annotated

from app.schemas.user import RegisterRequest, RegisterResponse
from app.services.auth_service import AuthService
from app.db.session import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

auth_router = APIRouter()

@auth_router.post("/register")
def register_user(user_data : RegisterRequest, db : Session = Depends(get_db) ):
    return AuthService().register_user(user_data, db)


@auth_router.post("/login")
def login_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db : Session = Depends()):
    return AuthService().login_user(form_data, db) 