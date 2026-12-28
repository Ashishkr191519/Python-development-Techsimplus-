import jwt
from src.user.dtos import userSchema,LoginSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import HTTPException,status,Request
from pwdlib import PasswordHash
from src.utils.settings import settings
from datetime import datetime,timedelta
from jwt.exceptions import InvalidTokenError

password_hash = PasswordHash.recommended()
def get_password_hash(password):
    return password_hash.hash(password)
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)
    
def register(body:userSchema,db:Session):

    '''first we validate username'''
    is_user=db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(status_code=400,detail="username already exist")
    
    '''then we validate email'''
    is_email = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_email:
            raise HTTPException(status_code=400,detail="email already exist")
    
    hash_password = get_password_hash(body.password)
    new_user = UserModel(
            fullname = body.fullname,
            username=body.username,
            hash_password = hash_password,
            email=body.email
            
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    
    return new_user
    
def login(body:LoginSchema,db:Session):
    
    login_user= db.query(UserModel).filter(UserModel.username == body.username).first()
    if not login_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=" invalid credential")
    
    if not verify_password(body.password,login_user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=" invalid credential")
    
    EXP_TIME= datetime.now()+timedelta(minutes=settings.EXP_TIME)
    
    token = jwt.encode({"_id":login_user.id,"username":login_user.username,"exp":EXP_TIME.timestamp()},settings.SECRET_KEY,settings.ALGORITHM)
    
    
    return {"Token":token}

# def is_authenticated(request:Request,db=Session):
#     try:
#         token = request.headers.get("authorization")
#         if not token:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Request")
        
#         actual_token = token.split(" ")[-1]
        
#         data = jwt.decode(actual_token,settings.SECRET_KEY,settings.ALGORITHM)
        
#         user_id =data.get("_id")
        
#         user = db.query(UserModel).filter(UserModel.id == user_id).first()
#         if not user:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are unauthorize")
        
            
        
        
#         return user
#     except InvalidTokenError:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are unauthorize")

