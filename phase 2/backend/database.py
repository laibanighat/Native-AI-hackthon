from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from config import settings

# Import models to populate SQLModel.metadata
# This must be done before create_async_engine for table creation
from models import Task  # noqa: F401

# Create async engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,  # Log SQL queries for debugging
    future=True,
    pool_size=20,
    max_overflow=0
)

async def init_db():
    async with engine.begin() as conn:
        # await conn.run_sync(SQLModel.metadata.drop_all)
        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session() -> AsyncSession:
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session
