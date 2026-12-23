from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """App settings, read from environment variables or .env."""

    model_config = SettingsConfigDict(env_file=".env")

    environment: Literal["development", "production"] = "development"
    cors_origins: list[str] = ["http://localhost:5173"]


settings = Settings()
