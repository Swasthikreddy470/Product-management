from .. import schemas,models
from fastapi import HTTPException,status
from ..hashing import Hash
from sqlalchemy.orm import Session

def create_user(request:schemas.UserCreate,db:Session):
    hashed_password = Hash.hash_password(request.password)
    
    new_user = models.User(username = request.username,password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_users(db:Session):
    return db.query(models.User).all()

def get_user(id:int,db:Session):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    return user

def delete_user(id:int,db:Session):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    db.delete(user)
    db.commit()
    return {"message":"User deleted successfully"}