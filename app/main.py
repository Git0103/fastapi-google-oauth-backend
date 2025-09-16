from fastapi import FastAPI
from app.routers import auth, orders, payments, restaurants, analytics
from dotenv import load_dotenv
import os

load_dotenv() 

app = FastAPI()

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(orders.router, prefix="/orders", tags=["orders"])
app.include_router(payments.router, prefix="/payments", tags=["payments"])
app.include_router(restaurants.router, prefix="/restaurants", tags=["restaurants"])
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])


@app.get("/")
async def root():
    return {"message": "Welcome to the Food Ordering Backend"}