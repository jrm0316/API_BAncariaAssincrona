from fastapi import FastAPI
from .database import engine, Base
from .routes import router

app = FastAPI(title="API Bancária Assíncrona")

app.include_router(router)


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)