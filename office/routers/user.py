from .. import schemas,models
from fastapi import HTTPException,status,APIRouter,Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..repository import user

router = APIRouter(prefix='/user',tags=['Users'])

@router.post('/',response_model=schemas.UserResponse,status_code=201)
def create_user(request:schemas.UserCreate,db:Session=Depends(get_db)):
    return user.create_user(request,db)

@router.get('/',response_model=list[schemas.UserResponse])
def get_users(db:Session=Depends(get_db)):
    return user.get_users(db)

@router.get('/{id}',response_model=schemas.UserResponse)
def get_user(id:int,db:Session=Depends(get_db)):
    return user.get_user(id,db)

@router.delete('/{id}',status_code=204)
def delete_user(id:int,db:Session=Depends(get_db)):
    return user.delete_user(id,db)