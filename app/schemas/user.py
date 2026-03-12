from pydantic import BaseModel, EmailStr
from typing import List


class RegisterRequest(BaseModel):
    name : str
    email : EmailStr
    password : str
    confirm_password : str 


class RegisterResponse(BaseModel):
    message : str 


class CurrentUserResponse(BaseModel):
    Name : str
    Email : str


class LoginResponse(BaseModel):
    access_token : str
    refresh_token : str


class AllUserResponse(BaseModel):
    Users : List[str]