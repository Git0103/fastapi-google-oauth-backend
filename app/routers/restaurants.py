from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Restaurant, Area
from pydantic import BaseModel

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class RestaurantCreate(BaseModel):
    restaurantname: str
    area: Area

@router.post("/")
def create_restaurant(rest: RestaurantCreate, db: Session = Depends(get_db)):
    new_restaurant = Restaurant(
        restaurantname=rest.restaurantname,
        area=rest.area
    )
    db.add(new_restaurant)
    db.commit()
    db.refresh(new_restaurant)
    return {"restaurantid": str(new_restaurant.restaurantid)}

@router.get("/")
def list_restaurants(db: Session = Depends(get_db)):
    restaurants = db.query(Restaurant).all()
    return [{"restaurantid": str(r.restaurantid), "restaurantname": r.restaurantname, "area": r.area.value} for r in restaurants]
