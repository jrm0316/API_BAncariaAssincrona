from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm

from .database import get_db
from .schemas import *
from .services import deposit, withdraw, get_statement
from .auth import create_access_token, verify_token
from .models import Account

router = APIRouter()


# LOGIN SIMPLES (mock)
@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # MOCK: qualquer usuário vira account_id = 1
    token = create_access_token({"sub": "1"})
    return {"access_token": token, "token_type": "bearer"}


@router.post("/accounts")
async def create_account(data: AccountCreate, db: AsyncSession = Depends(get_db)):
    account = Account(owner=data.owner)
    db.add(account)
    await db.commit()
    await db.refresh(account)
    return account


@router.post("/deposit/{account_id}")
async def deposit_route(
    account_id: int,
    data: TransactionCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(verify_token)
):
    return await deposit(db, account_id, data.amount)


@router.post("/withdraw/{account_id}")
async def withdraw_route(
    account_id: int,
    data: TransactionCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(verify_token)
):
    return await withdraw(db, account_id, data.amount)


@router.get("/statement/{account_id}", response_model=StatementResponse)
async def statement_route(
    account_id: int,
    db: AsyncSession = Depends(get_db),
    user=Depends(verify_token)
):
    return await get_statement(db, account_id)