from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings


def _normalize_database_url(database_url: str) -> str:
    """非同期エンジンで使えるように接続 URL を補正する。"""
    if database_url.startswith("postgresql+asyncpg://"):
        return database_url
    if database_url.startswith("postgresql://"):
        return database_url.replace("postgresql://", "postgresql+asyncpg://", 1)
    return database_url


if settings.database_url is None:
    raise RuntimeError("DATABASE_URL が設定されていません。")


# Supabase の DATABASE_URL を使って非同期エンジンを構成する
ASYNC_DATABASE_URL = _normalize_database_url(settings.database_url)

engine: AsyncEngine = create_async_engine(
    ASYNC_DATABASE_URL,
    pool_pre_ping=True,
)

# FastAPI 依存関係やサービス層から使うセッションファクトリ
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI の Depends で利用する非同期セッション供給関数。"""
    async with AsyncSessionLocal() as session:
        yield session
