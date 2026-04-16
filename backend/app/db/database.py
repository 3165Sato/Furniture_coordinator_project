from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings


# DATABASE_URL を優先し、未設定時のみローカル開発向け既定値を使う
DATABASE_URL = settings.database_url or "postgresql://postgres:postgres@localhost:5432/app"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
