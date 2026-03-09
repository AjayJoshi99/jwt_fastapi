from fastapi import FastAPI

from app.api.auth import auth_router
from app.db.base import Base
from app.db.session import engine
from app.exceptions.exceptions import UserAlreadyExists,  PasswordMismatch, UserDoesNotExist
from app.exceptions.handlers import user_exixts_exception , PasswordMismatch, user_does_not_exists


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_exception_handler(UserAlreadyExists, user_exixts_exception)
app.add_exception_handler(PasswordMismatch, PasswordMismatch)
app.add_exception_handler(UserDoesNotExist, user_does_not_exists)

app.include_router(router=auth_router, prefix="/auth", tags=['User Endpoints'])
