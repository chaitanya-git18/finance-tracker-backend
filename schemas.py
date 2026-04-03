from pydantic import BaseModel

class TransactionBase(BaseModel):
    amount: float
    type: str
    category: str
    date: str
    notes: str

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int

    class Config:
        orm_mode = True
