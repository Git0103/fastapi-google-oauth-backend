from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Order, Payment, Customer, Restaurant, FoodItem
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
import os

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic schema for order input
class OrderCreate(BaseModel):
    fooditem: FoodItem
    transactionid: str
    restaurantid: str

# Get current user from token
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    jwt_secret = os.getenv("JWT_SECRET")
    try:
        payload = jwt.decode(token, jwt_secret, algorithms=["HS256"])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication")
        user = db.query(Customer).filter(Customer.id == user_id).first()
        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        return user
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication")

@router.post("/place_order", status_code=status.HTTP_201_CREATED)
def place_order(order_data: OrderCreate, current_user: Customer = Depends(get_current_user), db: Session = Depends(get_db)):
    # Validate payment exists and is successful
    payment = db.query(Payment).filter(Payment.transactionid == order_data.transactionid).first()
    if not payment or payment.status != "pass_status":
        raise HTTPException(status_code=400, detail="Payment not successful or invalid")

    # Validate restaurant exists
    restaurant = db.query(Restaurant).filter(Restaurant.restaurantid == order_data.restaurantid).first()
    if not restaurant:
        raise HTTPException(status_code=400, detail="Invalid restaurant")

    # Create new order
    new_order = Order(
        fooditem=order_data.fooditem,
        transactionid=payment.transactionid,
        restaurantid=restaurant.restaurantid,
        customerid=current_user.id,
        createdat=datetime.utcnow()
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return {"order_id": str(new_order.orderid), "message": "Order placed successfully"}
