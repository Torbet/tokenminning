from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Cfg(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    db_url: str = "postgresql+asyncpg://token:token@localhost:5433/token"
    web_origin: str = "http://localhost:5173"
    llm_model: str = "google:gemini-2.5-flash-lite"
    google_api_key: str = ""
    max_attempts: int = 6


@lru_cache
def cfg() -> Cfg:
    return Cfg()
