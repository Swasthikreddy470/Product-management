from .. import schemas,models
from fastapi import HTTPException,status
from sqlalchemy.orm import Session

def create_order(request:schemas.OrderCreate,db:Session):
    product = db.query(models.Product).filter(models.Product.id == request.product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not found") 
    
    user = db.query(models.User).filter(models.User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    
    new_order = models.Order(**request.dict())
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

def get_orders(db:Session):
    return db.query(models.Order).all()

def get_order(id:int,db:Session):
    order = db.query(models.Order).filter(models.Order.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Order not found")
    return order

def delete_order(id:int,db:Session):
    order = db.query(models.Order).filter(models.Order.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Order not found")
    db.delete(order)
    db.commit()
    return {"message":"Order deleted successfully"}