from passlib.context import CryptContext
from jose import jwt 
from datetime import datetime 

from app.schemas.token import Token
from app.core.config import settings

password_context = CryptContext(schemes=[settings.ENCRYPTION_ALGO])


def get_hashed_password(password: str) -> str:
    hashed = password_context.hash(password)
    print(hashed)
    return hashed


def verify_password(password: str, hashed_pass: str) -> bool:
    print(password_context.verify(password, hashed_pass))


def create_access_token(payload : dict, expires_delta: int = None) -> Token:
    if expires_delta is not None:
        expires_delta = datetime.utcnow() + expires_delta
    else:
        expires_delta = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    payload.update({"exp": expires_delta})
    encoded_jwt = jwt.encode(payload, settings.SECRET_KEY, settings.ALGORITHM)
    return encoded_jwt