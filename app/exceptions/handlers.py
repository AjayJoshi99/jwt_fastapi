from fastapi.responses import JSONResponse
from fastapi import status
from .exceptions import UserAlreadyExists, PasswordMismatch, UserDoesNotExist


def user_exixts_exception(exception : UserAlreadyExists):
    return JSONResponse(
        status_code= status.HTTP_302_FOUND,
        content={
            "Message" : exception.detail
        }
    )

def password_missmatched(exception : PasswordMismatch):
    return JSONResponse(
        status_code= status.HTTP_409_CONFLICT,
        content={
            "Message" : exception.detail
        }
    )

def user_does_not_exists(exception : UserDoesNotExist):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={
            'Message' : exception.detail
        }
    )