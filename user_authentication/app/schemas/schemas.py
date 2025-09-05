from pydantic import BaseModel,EmailStr
from datetime import datetime

from typing import Optional
class UserCreate(BaseModel):
    name : str
    email : EmailStr
    password : str

class UserOut(BaseModel):
    id : int
    name : str
    email : EmailStr
    created_at : datetime
    class config:
        orm_mode = True

class UserUpdate(BaseModel):
    name:str
    email: EmailStr
class UserLogin(BaseModel):
    email : EmailStr
    password : str
class UserLoginOut(BaseModel):
    email : EmailStr
    message:str
    class config:
        orm_mode = True


class Token(BaseModel):
    access_token:str
    token_type :str

class TokenData(BaseModel):
    id :Optional[str] = None