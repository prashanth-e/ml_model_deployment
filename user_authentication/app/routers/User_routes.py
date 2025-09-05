from fastapi import status, HTTPException, APIRouter, Depends, Response
from ..database.db_connection import get_db
from sqlalchemy.orm import Session
from sqlalchemy import and_
from ..schemas import schemas
from ..models import db_models
from typing import List
from ..utils import utils

from ..utils.oauth2 import get_current_user
router = APIRouter(prefix= '/users',tags=['User'])


@router.get('/',response_model=List[schemas.UserOut])
def get_users(db: Session = Depends(get_db),get_current_user: int = Depends(get_current_user)):
    all_users = db.query(db_models.User).all()
    #select * from users;
    # print(list_users)
    return all_users

@router.get('/{id}',response_model=schemas.UserOut)
def get_user(id : int, db : Session = Depends(get_db)):
    user = db.query(db_models.User).filter(db_models.User.id == id).first()
    if not user :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail =f"User with id : {id} does not exist" )

    return user



@router.post('/create_users/',status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
def create_users(user: schemas.UserCreate,db: Session = Depends(get_db),get_current_user: int = Depends(get_current_user)):
    # new_user = db_models.User(name = user.name,
    #                           email = user.email,
    #                           password = user.password)
    
    hashed_password = utils.hash(user.password)
    user.password = hashed_password
    new_user = db_models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_users(id: int, db: Session = Depends(get_db),get_current_user: int = Depends(get_current_user)):
    
    user_delete = db.query(db_models.User).filter(db_models.User.id == id )

    if user_delete.first() == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id : {id} doesn't exists")

    user_delete.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put('/{id}',response_model=schemas.UserOut)
def update_users(id: int, user_info:schemas.UserUpdate, db: Session = Depends(get_db),get_current_user: int = Depends(get_current_user)):
    
    user_update = db.query(db_models.User).filter(db_models.User.id == id )

    updated_user = user_update.first()
    if updated_user == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id : {id} doesn't exists")

    user_update.update(user_info.dict(),synchronize_session=False)
    db.commit()
    return user_update.first()


@router.post('/',response_model = schemas.UserLoginOut)
def login(user_credentials : schemas.UserLogin,db:Session = Depends(get_db)):
    
    user = db.query(db_models.User).filter(
        and_(
        db_models.User.email == user_credentials.email,
        db_models.User.password == user_credentials.password
    )
    ).first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid username or password")
  
    return {
        "message": "Login successful",
        "email": user_credentials.email
    }