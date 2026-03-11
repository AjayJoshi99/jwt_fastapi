from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository 
from app.exceptions.exceptions import UnauthenticatedAccess, TokenExpired
from app.core.security import is_expired
from app.schemas.token import Token
from app.core.dependencies import get_current_user


class UserServices:
    def __init__(self, db : Session):
        self.db = db
        self.repo = UserRepository(db)

    def curr_user(self, token : Token):
        '''  
            This method retrives current user data using Token
        '''
        try : 

            data = get_current_user(token)

            if is_expired(data.get("exp")): 
                raise TokenExpired("Token is expired")

            with self.db.begin() : 
                return self.repo.get_curr_user_repo(data)
            
        except Exception as e:
            raise e
        
    def get_all_user_service(self, token : Token):
        '''  
            This method verifies admins and returns all users
        '''
        try : 

            data = get_current_user(token)
            
            if is_expired(data.get("exp")): 
                raise TokenExpired("Token is expired")

            if not data.get('is_admin'):
                raise UnauthenticatedAccess("Admin only access", user_id=data.get("user_id")) 

            with self.db.begin():
                return self.repo.get_all_users()
            
        except Exception as e:
            raise e