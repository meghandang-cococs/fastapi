from fastapi import FastAPI, Depends, HTTPException
from typing import Annotated
from jose import jwt, JWTError

from pydantic import BaseModel
from sqlalchemy.orm import Session
from starlette import status
from TodoApp.routers.auth import oauth2_bearer

from models import *
from database import engine, SessionLocal

app = FastAPI()

Base.metadata.create_all(bind = engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def get_current_user(token: str = Depends(oauth2_bearer)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms = [ALGORITHM])
        username: str = payload.get('sub')
        user_id: int = payload.get('id')
        user_role: str = payload.get('role')
        if username is None or user_id is None:
            raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED,
                                detail = 'Could not validate credentials')
        return {'username': username, 'user_id': user_id, 'user_role': user_role}
    except JWTError:
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED,)

@app.get("/")
async def read_all(db: Annotated[Session, Depends(get_db)]):
    return db.query(Profile).all()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]
SECRET_KEY = 'bc74bb305941d6500df275cd41bb699f6cd81152c56291d03b909e6dca48d908'
ALGORITHM = 'HS256'


class CreateUserRequest(BaseModel):
    parent1_fname: str
    parent1_lname : str
    email1 : str
    parent2_fname : str
    parent2_lname : str
    email2 : str
    phone1 : str
    phone2 : str
    """
    address = str
    city = str
    state = str
    zip_code = str
    emergency_contact_name = str
    emergency_contact_phone = str
    emergency_contact_relation = str
    """
@app.post("/", status_code = status.HTTP_201_CREATED)
async def create_family_profile(db: db_dependency,
                      create_user_request: CreateUserRequest):
    create_profile_model = Profile(
        parent1_fname = create_user_request.parent1_fname,
        parent1_lname = create_user_request.parent1_lname,
        email1 = create_user_request.email1,
        parent2_fname = create_user_request.parent2_fname,
        parent2_lname = create_user_request.parent2_lname,
        email2 = create_user_request.email2,
        phone1 = create_user_request.phone1,
        phone2 = create_user_request.phone2
    )

    db.add(create_profile_model)
    db.commit()

@app.put("/{family_id}", status_code = status.HTTP_200_OK)
async def update_family_profile(db: db_dependency, user: user_dependency, )


