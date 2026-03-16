from .. import schemas,models
from fastapi import HTTPException,status,APIRouter,Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..token import create_access_token
from ..hashing import Hash
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(tags=["Authentication"])

@router.post('/login',response_model=schemas.Token)

def login(request:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):

    user = db.query(models.User).filter(models.User.username == request.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Invalid credentials")
    
    if not Hash.verify_password(request.password,user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Incorrect Password")
    
    access_token = create_access_token(data={"sub":user.username})

    return {"access_token":access_token,"token_type":"bearer"}

