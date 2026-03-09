from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository 

from app.schemas.user import RegisterRequest, RegisterResponse


class AuthService:

    def __init__(self):
        self.repo = UserRepository()

    def register_user(self, user_data : RegisterRequest, db : Session) -> RegisterResponse:
        '''This method registers user via repository'''
        with db.begin() :
            return self.repo.register_user_repo(user_data, db)

    def login_user(self, user_data, db : Session):
        with db.begin() : 
            return self.repo.login_repo(user_data, db)