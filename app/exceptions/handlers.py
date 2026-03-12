from fastapi.responses import JSONResponse
from fastapi import status, Request
from datetime import datetime 

from .exceptions import NoTaskForUser, UserAlreadyExists, PasswordMismatch, UserDoesNotExist, NoTaskForUser, AccountLockException


def user_exixts_exception(request: Request,exception : UserAlreadyExists):
    return JSONResponse(
        status_code= 302,
        content={
            "Message" : exception.detail,
            "status_code" : 401,
            "name" : exception.name,
            "Time" : datetime.now().isoformat()
        }
    )

def password_missmatched(request: Request, exception : PasswordMismatch):
    return JSONResponse(
        status_code= status.HTTP_409_CONFLICT,
        content={
            "Message" : exception.detail,
            "Time" : datetime.now().isoformat()
        }
    )

def user_does_not_exists(request: Request, exception : UserDoesNotExist):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={
            'Message' : exception.detail,
            "Name " : exception.name,
            "Time" : datetime.now().isoformat()
        }
    )

def task_not_exixts_for_user(request: Request, exception :NoTaskForUser):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            'Message' : exception.detail,
            "Task_id" : exception.task_id,
            "User_id" : exception.user_id,
            "Time" : datetime.now().isoformat()
        }
    )

def admin_only_resource(request: Request, exception :NoTaskForUser):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={
            'Message' : exception.detail,
            "User_id" : exception.user_id,
            "Time" : datetime.now().isoformat()
        }
    )


def invalid_token(request: Request, exception :NoTaskForUser):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={
            'Message' : exception.detail,
            "Time" : datetime.now().isoformat()
        }
    )


def token_expired(request: Request, exception :NoTaskForUser):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={
            'Message' : exception.detail,
            "Time" : datetime.now().isoformat()
        }
    )


def account_lock_handler(request : Request, exception : AccountLockException):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            'Message' : exception.detail,
            "Time" : datetime.now().isoformat(),
            "Retry time" : "10 minutes"
        }
    )