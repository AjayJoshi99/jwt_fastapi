from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    SECRET_KEY : str 
    ALGORITHM : str
    ACCESS_TOKEN_EXPIRE_MINUTES : int 
    REFRESH_TOKEN_EXPIRE_MINUTES : int 
    ENCRYPTION_ALGO : str


settings = Settings()