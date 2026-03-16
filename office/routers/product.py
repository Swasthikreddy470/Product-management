from .. import schemas,models
from fastapi import HTTPException,status,APIRouter,Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..repository import product
from ..oauth2 import get_current_user

router = APIRouter(prefix='/product',tags=['Products'])

@router.post('/',response_model=schemas.ProductResponse,status_code=201)
def create_product(request:schemas.ProductCreate,db:Session=Depends(get_db)):
    return product.create_product(request,db)

@router.get('/',response_model=list[schemas.ProductResponse])
def get_products(db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return product.get_products(db)

@router.get('/{id}',response_model=schemas.ProductResponse)
def get_product(id:int,db:Session=Depends(get_db)):
    return product.get_product(id,db)

@router.delete('/{id}',status_code=204)
def delete_product(id:int,db:Session=Depends(get_db)):
    return product.delete_product(id,db)

