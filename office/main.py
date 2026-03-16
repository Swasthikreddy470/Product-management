from fastapi import FastAPI
from .routers import authentication,user,product,order

app = FastAPI(title="Product API")

app.include_router(authentication.router)
app.include_router(product.router)
app.include_router(order.router)
app.include_router(user.router)
