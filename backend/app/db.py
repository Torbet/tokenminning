from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.cfg import cfg
from app.models import Base

engine = create_async_engine(cfg().db_url, pool_pre_ping=True)
Session = async_sessionmaker(engine, expire_on_commit=False)


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def db() -> AsyncIterator[AsyncSession]:
    async with Session() as session:
        yield session
