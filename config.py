"""Nexora runtime configuration loaded from environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings.

    Values come from ``NEXORA_*`` environment variables and optionally a
    local ``.env`` file. The ``.env`` file is not committed to Git.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="NEXORA_",
        extra="ignore",
    )

    app_name: str = "Nexora Engineering Intelligence"
    environment: str = "development"
    debug: bool = False
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""

    return Settings()
