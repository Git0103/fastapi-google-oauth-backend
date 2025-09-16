from pydantic import BaseModel
from typing import Optional
from enum import Enum

class FoodItem(str, Enum):
    veg_manchurian = "veg manchurian"
    chicken_manchurian = "chicken manchurian"
    veg_fried_rice = "veg fried rice"
    chicken_noodles = "chicken noodles"

class PaymentStatus(str, Enum):
    pass_status = "pass"
    fail_status = "fail"

class PaymentType(str, Enum):
    upi = "UPI"
    card = "card"

class Area(str, Enum):
    mumbai = "Mumbai"
    bangalore = "Bangalore"

class CustomerBase(BaseModel):
    name: str
    googleid: str
    age: Optional[int] = None

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: str
    class Config:
        orm_mode = True

class PaymentBase(BaseModel):
    paymenttype: PaymentType
    status: PaymentStatus

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    transactionid: str
    class Config:
        orm_mode = True

class RestaurantBase(BaseModel):
    restaurantname: str
    area: Area

class RestaurantCreate(RestaurantBase):
    pass

class Restaurant(RestaurantBase):
    restaurantid: str
    class Config:
        orm_mode = True

class OrderBase(BaseModel):
    fooditem: FoodItem

class OrderCreate(OrderBase):
    transactionid: str
    restaurantid: str

class Order(OrderBase):
    orderid: str
    customerid: str
    createdat: str
    class Config:
        orm_mode = True
