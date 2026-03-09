from sqlalchemy.orm import Session

from app.models.user import Users
from app.exceptions.exceptions import UserAlreadyExists, PasswordMismatch, UserDoesNotExist
from app.schemas.user import RegisterResponse, RegisterRequest
from app.core.security import get_hashed_password, verify_password, create_access_token
from app.schemas.token import Token

class UserRepository:
    
    def register_user_repo(self, user_data : RegisterRequest, db : Session) -> RegisterResponse:
        '''This method registes user and stores data into database'''

        try : 
            data = user_data.model_dump() 

            if data['password'] != data['confirm_password']: 
                raise PasswordMismatch("Password and confirm Password must be same")
            
            check_email = db.query(Users).filter(Users.email == data['email']).all()
            check_name = db.query(Users).filter(Users.name == data['name']).all()
            if check_email or  check_name:
                raise UserAlreadyExists("User already Exists with Same Username or Email")

            user = Users(name=data['name'], email=data['email'], hash_password=get_hashed_password(data['password']), is_admin=False)
            db.add(user)
            db.flush()

            return {"message" : "User Registed Succusefully, Now You should Login"}
        
        except Exception as e :
            return e
        

    def login_repo(self, user_data, db) -> Token:
        data = user_data.model_dump() 
        result = db.query(Users).filter(Users.email == data['email'])
        if (not result) or (not verify_password(data['password'], result['hash_password'])):
            UserDoesNotExist("User does not exists")
        return create_access_token(result)
        
        
    
    
