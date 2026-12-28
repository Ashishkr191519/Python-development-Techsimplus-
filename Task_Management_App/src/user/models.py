from sqlalchemy import Column,Integer,String,Boolean,DateTime
from src.utils.db import Base


class UserModel(Base):
    __tablename__ = "user_table"
    
    id = Column(Integer,primary_key=True)
    fullname = Column(String)
    username=Column(String,nullable=False)
    hash_password = Column(String,nullable=False)
    email=Column(String)
    
     
    