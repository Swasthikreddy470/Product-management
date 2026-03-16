from .. import schemas,models
from fastapi import HTTPException,status,APIRouter,Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..repository import order

router = APIRouter(prefix='/order',tags=['Orders'])

@router.post('/',response_model=schemas.OrderResponse,status_code=201)
def create_order(request:schemas.OrderCreate,db:Session=Depends(get_db)):
    return order.create_order(request,db)

@router.get('/',response_model=list[schemas.OrderResponse])
def get_orders(db:Session=Depends(get_db)):
    return order.get_orders(db)

@router.get('/{id}',response_model=schemas.OrderResponse)
def get_order(id:int,db:Session=Depends(get_db)):
    return order.get_order(id,db)

@router.delete('/{id}',status_code=204)
def delete_order(id:int,db:Session=Depends(get_db)):
    return order.delete_order(id,db)