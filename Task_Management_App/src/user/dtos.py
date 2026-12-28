from pydantic import BaseModel


class userSchema(BaseModel):
    fullname:str
    username:str
    password:str
    email:str
    

class userResponseSchema(BaseModel):
    id:int
    fullname:str
    username:str
    email:str
    
class LoginSchema(BaseModel):
    username:str
    password:str