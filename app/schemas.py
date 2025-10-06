from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class PaymentCreate(BaseModel):
    amount : float
    currency: str
    recipient: str
    description : str | None = None
    

class PaymentResponse (BaseModel):
    id:int
    amount:float
    currency : str
    recipient: str
    description: str | None
    timestamp:str
    sender:str