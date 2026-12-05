from fastapi import APIRouter, Depends, status

user_routes = APIRouter(prefix="/user")



@user_routes.post("/register")
def register(body, db=):