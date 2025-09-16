from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Payment, PaymentStatus, PaymentType
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class PaymentCreate(BaseModel):
    paymenttype: PaymentType
    status: PaymentStatus

@router.post("/create_payment")
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    new_payment = Payment(
        paymenttype=payment.paymenttype,
        status=payment.status,
        createdat=datetime.utcnow()
    )
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)
    return {"transactionid": str(new_payment.transactionid), "status": new_payment.status.value}
