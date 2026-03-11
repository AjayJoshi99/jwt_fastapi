from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.repositories.user_repository import UserRepository 
from app.exceptions.exceptions import InvalidToken, TokenExpired
from app.core.security import create_access_token, is_expired
from app.schemas.user import RegisterRequest, RegisterResponse
from app.schemas.token import Token
from app.core.dependencies import get_current_user


class AuthService:

    def __init__(self, db : Session):
        self.db = db
        self.repo = UserRepository(db)

    def register_user(self, user_data : RegisterRequest) -> RegisterResponse:
        '''
            This method registers user via repository
        '''
        with self.db.begin() :
            
            return self.repo.register_user_repo(user_data)
        
    def register_admin(self, user_data : RegisterRequest) -> RegisterResponse:
        '''
            This method registers admin via repository
        '''
        with self.db.begin() :

            return self.repo.register_admin_repo(user_data)

    def login_user(self, user_data : OAuth2PasswordRequestForm):
        '''  
            This method used for verifying login credentials
        '''

        with self.db.begin() : 

            return self.repo.login_repo(user_data)
        
    def refresh_token_service(self, token : Token):
        '''  
            This method validate refresh token and creates new access token
        '''
        user_data = get_current_user(token)
        token_type = user_data.get("type", None)

        exp_date = user_data.get("exp") 
        
        if is_expired(exp_date) : 
            raise TokenExpired("Token is expired")
        
        if token_type == "refresh" :

            user_data.pop("exp")
            user_data.pop("type")

            return create_access_token(user_data)

        raise InvalidToken("Invalid token, Please enter Refresh token")
        