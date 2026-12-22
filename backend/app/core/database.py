"""数据库接入：SQLAlchemy 2.0 异步引擎与会话（PostgreSQL 15 / asyncpg）。

31 张表的 ORM 模型、软删除 Mixin 与命名约定于 M1-02 按《数据库设计文档》第 4/6 章落地。
"""

from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.core.config import get_settings


class Base(DeclarativeBase):
    """所有 ORM 模型的统一基类。"""


_settings = get_settings()

engine = create_async_engine(
    _settings.database_url,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
)

AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_db() -> AsyncIterator[AsyncSession]:
    """FastAPI 依赖：请求级异步会话。"""
    async with AsyncSessionLocal() as session:
        yield session
