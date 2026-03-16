from pydantic import BaseModel
from typing import Optional,List

class UserCreate(BaseModel):
    username : str
    password : str

class UserResponse(BaseModel):
    id : int
    username : str

    orders : List[OrderResponse] = []

    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    name : str
    price : float
    stock : int
    
class ProductUpdate(BaseModel):
    name : Optional[str] = None
    price : Optional[float] = None
    stock : Optional[int] = None

class ProductResponse(BaseModel):
    id : int
    name : str
    price : float
    stock : int

    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    user_id : int
    product_id : int
    quantity : int

class OrderResponse(BaseModel):
    id : int
    user_id : int
    product_id : int
    quantity : int

    class Config:
        from_attributes = True

class Login(BaseModel):
    username : str
    password : str

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    username : Optional[str] = None