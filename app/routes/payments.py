from fastapi import APIRouter,Depends,HTTPException,status
from datetime import datetime
from typing import List
from app.schemas import PaymentCreate, PaymentResponse
from app.auth import get_current_user

router = APIRouter()

#in-mmeory mock db
payments_db = []

#create a payment (protected route)

@router.post("/", response_model=PaymentResponse,status_code=status.HTTP_201_CREATED)
async def create_payment(
    payment:PaymentCreate, current_user:str = Depends(get_current_user)
):
    new_payment = {
        "id": len(payments_db) +1,
        "amount":payment.amount,
        "currency":payment.currency.upper(),
        "recipient":payment.recipient,
        "description":payment.description,
        "timestamp":datetime.utcnow().isoformat(),
        "sender": current_user,
    }

    payments_db.append(new_payment)
    return new_payment

#fetch all payments (protected route)
@router.get("/", response_model=List[PaymentResponse])
async def get_payments(current_user: str = Depends(get_current_user)):
    return [p for p in payments_db if p["sender"] == current_user]

#get single payment
@router.get("/{payment_id}", response_model=PaymentResponse)
async def get_payment(payment_id: int, current_user: str = Depends(get_current_user)):
    payment = next((p for p in payments_db if p["id"] == payment_id and p["sender"] == current_user), None)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment


#delete a payment (protected route)
@router.delete("/{payment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_payment(payment_id: int, current_user: str = Depends(get_current_user)):
    global payments_db
    for p in payments_db:
        if p["id"] == payment_id and p["sender"] == current_user:
            payments_db = [x for x in payments_db if x["id"] != payment_id]
            return
    raise HTTPException(status_code=404, detail="Payment not found")
