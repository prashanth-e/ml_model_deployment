from fastapi import APIRouter,Depends,status,HTTPException

router = APIRouter(tags=['Authentication'])

from sqlalchemy.orm import Session

from ..database.db_connection import get_db

from ..models import db_models

from ..utils import utils

from ..utils import oauth2

from fastapi.security.oauth2 import OAuth2PasswordRequestForm

from ..schemas import schemas
@router.post('/login',response_model=schemas.Token)
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(db_models.User).filter(db_models.User.email == user_credentials.username).first()

    # print(user.email)
    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials")
    
    if not utils.verify(user_credentials.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials")
    

    access_token = oauth2.create_access_token(data = {'user_id':str(user.id)})

    return {"access_token":access_token,
            "token_type":"bearer"}