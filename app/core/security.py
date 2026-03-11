from passlib.context import CryptContext
from jose import jwt 
from fastapi import Depends
from datetime import datetime , timedelta, timezone

from app.schemas.token import Token
from app.core.config import settings
from app.exceptions.exceptions import TokenExpired


password_context = CryptContext(schemes=[settings.ENCRYPTION_ALGO])


def get_hashed_password(password: str) -> str:
    hashed = password_context.hash(password)
    print(hashed)
    return hashed


def verify_password(password: str, hashed_pass: str) -> bool:
    return password_context.verify(password, hashed_pass)


def create_access_token(payload : dict, expires_delta: int = None) -> Token:
    if expires_delta is not None:
        expires_delta = datetime.utcnow() + expires_delta
    else:
        expires_delta = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    payload.update({"exp": expires_delta})
    encoded_jwt = jwt.encode(payload, settings.SECRET_KEY, settings.ALGORITHM)
    return encoded_jwt

def create_refresh_token(payload : dict, expires_delta: int = None) -> Token:
    if expires_delta is not None:
        expires_delta = datetime.utcnow() + expires_delta
    else:
        expires_delta = datetime.utcnow() + timedelta(minutes=settings.REFRESH_TOKEN_EXPIRE_MINUTES)

    payload.update({"exp": expires_delta})
    payload.update({"type": "refresh"})
    encoded_jwt = jwt.encode(payload, settings.SECRET_KEY, settings.ALGORITHM)
    return encoded_jwt


def is_expired(exp_time : datetime) -> bool:
    if exp_time < datetime.now(timezone.utc).timestamp() :
        return True 
    return False
