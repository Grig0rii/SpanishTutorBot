from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
)

from app.config import config
from app.database.models import Base

engine = create_async_engine(
    config.database_url,
    echo=True,
)

session_factory = async_sessionmaker(
    engine,
    expire_on_commit=False,
)


async def init_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)