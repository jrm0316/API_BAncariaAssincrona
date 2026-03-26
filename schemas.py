from pydantic import BaseModel
from datetime import datetime


class Token(BaseModel):
    access_token: str
    token_type: str


class AccountCreate(BaseModel):
    owner: str


class TransactionCreate(BaseModel):
    amount: float


class TransactionResponse(BaseModel):
    id: int
    type: str
    amount: float
    created_at: datetime

    class Config:
        from_attributes = True


class StatementResponse(BaseModel):
    balance: float
    transactions: list[TransactionResponse]