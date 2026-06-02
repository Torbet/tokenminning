import os

import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

os.environ["DB_URL"] = "sqlite+aiosqlite:///:memory:"

from app.db import db  # noqa: E402
from app.main import app  # noqa: E402
from app.models import Base  # noqa: E402
from app.seed import Seeder  # noqa: E402


@pytest.fixture
async def client():
    from httpx import ASGITransport, AsyncClient

    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    Session = async_sessionmaker(engine, expire_on_commit=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with Session() as session:
        await Seeder().seed(session)

    async def test_db():
        async with Session() as session:
            yield session

    app.dependency_overrides[db] = test_db
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac
    app.dependency_overrides.clear()
