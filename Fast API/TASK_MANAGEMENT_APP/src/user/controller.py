from fastapi import HTTPException, status, Request
from src.user.dtos import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from pwdlib import PasswordHash
from src.utils.settings import Settings
from datetime import datetime, timedelta
import jwt
from jwt.exceptions import InvalidTokenError

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
     return password_hash.verify(plain_password, hashed_password)

     
## register

def register(body:UserSchema, db:Session):
     is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
     if is_user:
          raise HTTPException(404, detail="Username already exist..")


     is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
     if is_user:
          raise HTTPException(404, detail="email already exist...")

     hash_password = get_password_hash(body.password)

     new_user = UserModel(
          name = body.name,
          username = body.username,
          hash_password = hash_password,
          email = body.email
     )
     db.add(new_user)
     db.commit()
     db.refresh(new_user)


     return new_user


## login 

def login_user(body:LoginSchema, db:Session):
     user = db.query(UserModel).filter(UserModel.username == body.username).first()
     if not user:
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "You Enterd Wrong Username !")

     if not verify_password(body.password, user.hash_password):
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "You Enterd Wrong password !")

     exp_time = datetime.now() + timedelta(minutes=Settings.EXP_TIME)
     print(exp_time)

     token = jwt.encode({"_id": user.id, "exp": int(exp_time.timestamp())},Settings.SECRET_KEY, algorithm=Settings.ALGORITHM)

     return {"token":token}


## TOKEN Send - 

def is_authenticated(request:Request, db:Session):
     try:
          token = request.headers.get("authorization")
          if not token:
               raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")

          token = token.split(" ")[-1]

          data = jwt.decode(token,Settings.SECRET_KEY,algorithms=[Settings.ALGORITHM])
          user_id = data.get("_id")
          exp_time = int(data.get("exp"))

          current_time = datetime.now().timestamp()
          if current_time > exp_time:
               raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")

          user = db.query(UserModel).filter(UserModel.id == user_id).first()
          if not user:
               raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")

          return user
     
     except InvalidTokenError:
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")
