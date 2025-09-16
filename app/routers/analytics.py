from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import SessionLocal
from app.models import Order, Payment, Restaurant, FoodItem, Area

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Earnings of restaurants in Mumbai last month
@router.get("/earnings/mumbai_last_month")
def mumbai_last_month_earnings(db: Session = Depends(get_db)):
    from datetime import datetime, timedelta
    now = datetime.utcnow()
    start_date = now.replace(day=1) - timedelta(days=30)  # approx last month start
    end_date = now.replace(day=1)  # this month start

    earnings = (
        db.query(func.sum(Payment.transactionid))  # Assume earnings tracked somewhere, here simplified example
        .join(Order, Payment.transactionid == Order.transactionid)
        .join(Restaurant, Order.restaurantid == Restaurant.restaurantid)
        .filter(Restaurant.area == Area.mumbai)
        .filter(Payment.status == "pass_status")
        .filter(Order.createdat >= start_date, Order.createdat < end_date)
        .scalar()
    )
    return {"mumbai_last_month_earnings": earnings or 0}

# Total earnings from veg items in Bangalore
@router.get("/earnings/veg_bangalore")
def veg_bangalore_earnings(db: Session = Depends(get_db)):
    earnings = (
        db.query(func.sum(Payment.transactionid))  # Simulated earnings
        .join(Order, Payment.transactionid == Order.transactionid)
        .join(Restaurant, Order.restaurantid == Restaurant.restaurantid)
        .filter(Restaurant.area == Area.bangalore)
        .filter(Order.fooditem.in_([FoodItem.veg_manchurian, FoodItem.veg_fried_rice]))
        .filter(Payment.status == "pass_status")
        .scalar()
    )
    return {"veg_bangalore_earnings": earnings or 0}
