from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from app.schemas.user import CurrentUserResponse, AllUserResponse
from app.services.user_service import UserServices
from app.core.dependencies import get_db
from app.core.dependencies import oauth2_scheme


user_router = APIRouter()


@user_router.get("/me", response_model=CurrentUserResponse)
def get_curr_user(token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)):
    return UserServices(db).curr_user(token)


@user_router.get("/users", response_model=AllUserResponse)
def get_all_users(token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)):
    return UserServices(db).get_all_user_service(token)