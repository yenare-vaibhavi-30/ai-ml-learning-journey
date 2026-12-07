from fastapi import HTTPException
from src.user.dtos import UserSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def register(body:UserSchema, db:Session):
     is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
     if is_user:
          raise HTTPException(404, detail="Username already exist..")


     is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
     if is_user:
          raise HTTPException(404, detail="email already exist...")

     hash_password = get_password_hash(body.password)

     new_user = UserModel(
          name = Column(String)
          username = Column(String, nullable=False)
          hash_password = Column(String, nullable=False)
          email = Column(String)
     )


     return {"msg": "Registeration Done"}