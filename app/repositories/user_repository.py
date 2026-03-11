from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.models.user import Users
from app.exceptions.exceptions import UserAlreadyExists, PasswordMismatch, UserDoesNotExist
from app.schemas.user import RegisterResponse, RegisterRequest
from app.core.security import get_hashed_password, verify_password, create_access_token, create_refresh_token
from app.schemas.token import Token

class UserRepository:
    def __init__(self, db : Session):
        self.db = db
    
    def register_user_repo(self, user_data : RegisterRequest) -> RegisterResponse:
        '''
            This method registes user and stores data into database
        '''

        try : 
            data = user_data.model_dump() 

            if data['password'] != data['confirm_password']: 
                raise PasswordMismatch("Password and confirm Password must be same")
            
            check_email = self.db.query(Users).filter(Users.email == data['email']).all()
            check_name = self.db.query(Users).filter(Users.name == data['name']).all()

            if check_email or  check_name:
                raise UserAlreadyExists("User already Exists with Same Username or Email", name=data['name'])

            user = Users(name=data['name'], email=data['email'], hash_password=get_hashed_password(data['password']), is_admin=False)
            self.db.add(user)
            self.db.flush()

            return {"message" : "User Registed Succusefully, Now You should Login"}
        
        except Exception as e:
            return e
        
    def register_admin_repo(self, user_data : RegisterRequest) -> RegisterResponse:
            '''
                This method registes admin and stores data into database
            '''

            try : 
                data = user_data.model_dump() 

                if data['password'] != data['confirm_password']: 
                    raise PasswordMismatch("Password and confirm Password must be same")
                
                check_email = self.db.query(Users).filter(Users.email == data['email']).all()
                check_name = self.db.query(Users).filter(Users.name == data['name']).all()

                if check_email or  check_name:
                    raise UserAlreadyExists("Admin already Exists with Same Username or Email", name=data['name'])

                user = Users(name=data['name'], email=data['email'], hash_password=get_hashed_password(data['password']), is_admin=True)
                self.db.add(user)
                self.db.flush()

                return {"message" : "Admin Registed Succusefully, Now You should Login"}
            
            except Exception as e:
                return e    
        

    def login_repo(self, user_data : OAuth2PasswordRequestForm):
        ''' 
            This method checks login creadentials of user
        '''

        name = user_data.username
        passw = user_data.password
        result = self.db.query(Users).filter(Users.name == name).first()

        if (not result) or (not verify_password(passw, result.hash_password)):
            UserDoesNotExist("User does not exists", name=name)

        access_token = create_access_token({"name":result.name, "email":result.email, "is_admin": result.is_admin, "user_id":result.user_id})
        refresh_token = create_refresh_token({"name":result.name, "email":result.email, "is_admin": result.is_admin, "user_id":result.user_id})
        return {"access_token" : access_token, "refresh_token" : refresh_token}
        
        
    def get_curr_user_repo(self, data : dict):
        '''  
            This method retrives current user detail.
        '''
        name = data.get("name")
        result = self.db.query(Users).filter(Users.name == name).first()
        return {"Name" : result.name, "Email" : result.email}
        

    def get_all_users(self):
        '''  
            This methods returns all users
        '''

        result = self.db.query(Users.name).all()
        names = [ name[0] for name in result]

        return {"Users" : names }

        