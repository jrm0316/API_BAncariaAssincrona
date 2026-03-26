from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from .models import Account, Transaction


async def get_account(db: AsyncSession, account_id: int):
    result = await db.execute(select(Account).where(Account.id == account_id))
    account = result.scalar_one_or_none()

    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")

    return account


async def deposit(db: AsyncSession, account_id: int, amount: float):
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Valor inválido")

    account = await get_account(db, account_id)

    account.balance += amount

    transaction = Transaction(
        type="deposit",
        amount=amount,
        account_id=account.id
    )

    db.add(transaction)
    await db.commit()

    return transaction


async def withdraw(db: AsyncSession, account_id: int, amount: float):
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Valor inválido")

    account = await get_account(db, account_id)

    if account.balance < amount:
        raise HTTPException(status_code=400, detail="Saldo insuficiente")

    account.balance -= amount

    transaction = Transaction(
        type="withdraw",
        amount=amount,
        account_id=account.id
    )

    db.add(transaction)
    await db.commit()

    return transaction


async def get_statement(db: AsyncSession, account_id: int):
    account = await get_account(db, account_id)

    result = await db.execute(
        select(Transaction).where(Transaction.account_id == account_id)
    )

    transactions = result.scalars().all()

    return {
        "balance": account.balance,
        "transactions": transactions
    }