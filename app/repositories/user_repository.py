from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.models.user import Users
from app.exceptions.exceptions import UserAlreadyExists, PasswordMismatch, UserDoesNotExist
from app.schemas.user import RegisterResponse, RegisterRequest
from app.core.security import get_hashed_password, verify_password, create_access_token, create_refresh_token


class UserRepository:
    def __init__(self, db : Session):
        self.db = db
    
    def register_user_repo(self, user_data : RegisterRequest) -> RegisterResponse:
        '''
            This method registes user and stores data into database
        '''
        data = user_data.model_dump() 

        if data['password'] != data['confirm_password']: 
            raise PasswordMismatch("Password and confirm Password must be same")
        
        check_email = self.db.query(Users).filter(Users.email == data['email']).all()
        check_name = self.db.query(Users).filter(Users.name == data['name']).all()

        if check_email or  check_name:
            raise UserAlreadyExists("User already Exists with Same Username or Email", name=data['name'])

        user = Users(name=data['name'], 
                     email=data['email'], 
                     hash_password=get_hashed_password(data['password']), 
                     is_admin=False, 
                     refresh_token_version=0
                     )
        
        self.db.add(user)
        self.db.flush()

        return {"message" : "User Registed Succusefully, Now You should Login"}
        
    def register_admin_repo(self, user_data : RegisterRequest) -> RegisterResponse:
        '''
            This method registes admin and stores data into database
        '''

        data = user_data.model_dump() 

        if data['password'] != data['confirm_password']: 
            raise PasswordMismatch("Password and confirm Password must be same")
        
        check_email = self.db.query(Users).filter(Users.email == data['email']).all()
        check_name = self.db.query(Users).filter(Users.name == data['name']).all()

        if check_email or  check_name:
            raise UserAlreadyExists("Admin already Exists with Same Username or Email", name=data['name'])

        user = Users(name=data['name'], 
                     email=data['email'], 
                     hash_password=get_hashed_password(data['password']), 
                     is_admin=True, 
                     refresh_token_version=0
                     )
        
        self.db.add(user)
        self.db.flush()

        return {"message" : "Admin Registed Succusefully, Now You should Login"}
    
    def login_repo(self, user_data : OAuth2PasswordRequestForm) -> dict:
        ''' 
            This method checks login creadentials of user
        '''

        name = user_data.username
        passw = user_data.password
        result = self.db.query(Users).filter(Users.name == name).first()

        if (not result) or (not verify_password(passw, result.hash_password)):
            UserDoesNotExist("User does not exists", name=name)

        refresh_token_version = result.refresh_token_version+1

        result.refresh_token_version = refresh_token_version
        self.db.flush()

        access_token = create_access_token({"name":result.name, "email":result.email, "is_admin": result.is_admin, "user_id":result.user_id})
        refresh_token = create_refresh_token({"name":result.name, "email":result.email, "is_admin": result.is_admin, "user_id":result.user_id, "refresh_token_version": refresh_token_version})
        return {"access_token" : access_token, "refresh_token" : refresh_token}
        
    def get_curr_user_repo(self, data : dict) -> dict:
        '''  
            This method retrives current user detail.
        '''
        name = data.get("name")
        result = self.db.query(Users).filter(Users.name == name).first()
        return {"Name" : result.name, "Email" : result.email}
        
    def get_all_users(self) -> dict:
        '''  
            This methods returns all users
        '''
        result = self.db.query(Users.name).all()
        names = [ name[0] for name in result]

        return {"Users" : names }

    def get_refresh_token_version(self, user_id : int) -> int:
        '''  
            This method returns version of refresh token
        '''
        result = self.db.query(Users).filter(Users.user_id==user_id).first()
        return result.refresh_token_version
        
    def update_refresh_token_version(self, user_id : int, version : int) -> None :
        '''  
            This method updates version of refresh token
        '''
        user = self.db.query(Users).filter(Users.user_id==user_id).first()
        user.refresh_token_version = version
        self.db.flush()
        
        