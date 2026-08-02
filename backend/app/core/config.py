from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """環境変数を一元管理する設定クラス。"""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # 実行環境の基本設定
    environment: str = "development"
    api_prefix: str = "/api/v1"

    # 利用する LLM の切り替え設定
    llm_provider: Literal["local", "claude"] = "local"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "gemma3:27b"
    anthropic_api_key: str | None = None
    claude_model: str = "claude-haiku-4-5-20251001"
    openai_api_key: str | None = None

    # Supabase / DB 接続設定
    supabase_url: str | None = None
    supabase_key: str | None = None
    database_url: str | None = None

    # 外部 API 設定
    rakuten_app_id: str


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
