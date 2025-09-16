import enum
import uuid
from sqlalchemy import Column, String, Integer, Enum, ForeignKey, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .database import Base

class PaymentStatus(enum.Enum):
    pass_status = "pass"
    fail_status = "fail"

class PaymentType(enum.Enum):
    upi = "UPI"
    card = "card"

class FoodItem(enum.Enum):
    veg_manchurian = "veg manchurian"
    chicken_manchurian = "chicken manchurian"
    veg_fried_rice = "veg fried rice"
    chicken_noodles = "chicken noodles"

class Area(enum.Enum):
    mumbai = "Mumbai"
    bangalore = "Bangalore"

class Customer(Base):
    __tablename__ = "customers"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    googleid = Column(String, unique=True, nullable=False)
    age = Column(Integer, nullable=True)

    orders = relationship("Order", back_populates="customer")

class Payment(Base):
    __tablename__ = "payments"
    transactionid = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    status = Column(Enum(PaymentStatus), nullable=False)
    paymenttype = Column(Enum(PaymentType), nullable=False)
    createdat = Column(TIMESTAMP, nullable=False)

    orders = relationship("Order", back_populates="payment")

class Restaurant(Base):
    __tablename__ = "restaurants"
    restaurantid = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    restaurantname = Column(String, nullable=False)
    area = Column(Enum(Area), nullable=False)

    orders = relationship("Order", back_populates="restaurant")

class Order(Base):
    __tablename__ = "orders"
    orderid = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    fooditem = Column(Enum(FoodItem), nullable=False)
    transactionid = Column(UUID(as_uuid=True), ForeignKey("payments.transactionid"))
    restaurantid = Column(UUID(as_uuid=True), ForeignKey("restaurants.restaurantid"))
    customerid = Column(UUID(as_uuid=True), ForeignKey("customers.id"))
    createdat = Column(TIMESTAMP, nullable=False)

    payment = relationship("Payment", back_populates="orders")
    restaurant = relationship("Restaurant", back_populates="orders")
    customer = relationship("Customer", back_populates="orders")
