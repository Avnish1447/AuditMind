from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings for the Python ML service. Postgres and auth belong to the Spring backend."""

    service_name: str = "AuditMind ML Service"
    api_version: str = "0.1.0"
    llm_provider: str = "template"  # template | groq | huggingface
    groq_api_key: str = ""
    huggingface_api_token: str = ""

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
