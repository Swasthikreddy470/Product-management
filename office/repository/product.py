from .. import schemas,models
from fastapi import HTTPException,status
from sqlalchemy.orm import Session

def create_product(request:schemas.ProductCreate,db:Session):
    new_product = models.Product(**request.dict())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def get_products(db:Session):
    return db.query(models.Product).all()

def get_product(id:int,db:Session):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not found")
    return product

def delete_product(id:int,db:Session):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not found")
    db.delete(product)
    db.commit()
    return {"message":"Product deleted successfully"}