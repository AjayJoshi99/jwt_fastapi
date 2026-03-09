from pydantic import BaseModel, EmailStr

class RegisterRequest(BaseModel):
    name : str
    email : EmailStr
    password : str
    confirm_password : str 


class RegisterResponse(BaseModel):
    message : str 

