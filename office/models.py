from sqlalchemy import Column,Float,Integer,String,ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,index=True)
    username = Column(String,unique=True)
    password = Column(String)
    is_admin = Column(Integer,default=0)
    orders = relationship("Order",back_populates="user",cascade="all, delete")
    
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    price = Column(Float)
    stock = Column(Integer)

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer,primary_key=True,index=True)
    quantity = Column(Integer)
    
    user_id = Column(Integer,ForeignKey("users.id"))
    product_id = Column(Integer,ForeignKey("products.id"))
    
    user = relationship("User",back_populates="orders")
    