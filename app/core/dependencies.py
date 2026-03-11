from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt 

from app.db.session import session_local
from app.core.config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def get_current_user(token):
    data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
    return data


def get_db():
    db = session_local()
    try : 
        yield db 
    finally : 
        db.close() 