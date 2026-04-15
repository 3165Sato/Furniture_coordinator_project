from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    environment: str = "development"
    api_prefix: str = "/api/v1"

    supabase_url: str | None = None
    supabase_db_url: str | None = None
    supabase_service_role_key: str | None = None

    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "gemma3:27b"

    claude_api_key: str | None = None
    claude_model: str = "claude-haiku-4-5-20251001"

    openai_api_key: str | None = None
    openai_embedding_model: str = "text-embedding-3-small"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
