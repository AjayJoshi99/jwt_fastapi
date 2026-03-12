from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.repositories.user_repository import UserRepository 
from app.exceptions.exceptions import InvalidToken, TokenExpired
from app.core.security import create_access_token, is_expired, create_refresh_token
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
        token_version = user_data.get("refresh_token_version")
        
        actual_version = self.repo.get_refresh_token_version(user_data.get('user_id'))

        exp_date = user_data.get("exp") 
        
        if is_expired(exp_date) : 
            raise TokenExpired("Token is expired")
        
        if token_version != actual_version :
            raise TokenExpired("Current Refresh token is revokes. Login again")
        
        if token_type != "refresh" :
            raise InvalidToken("Invalid token, Please enter Refresh token")

        user_data.pop("exp")
        user_data.pop("type")
        
        access_token = create_access_token(user_data)

        user_data.update({"refresh_token_version" : actual_version+1})
        refresh_token = create_refresh_token(user_data)

        try : 
            self.repo.update_refresh_token_version(user_data.get("user_id"), actual_version+1)
            self.db.commit() 
        except Exception as e:
            self.db.rollback()

        return {"access_token" : access_token, "refresh_token" : refresh_token}

        
        