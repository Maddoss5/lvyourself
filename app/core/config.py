from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "CONFIGAPP"
    APP_VERSION: str = "1.0.0"
    APP_ENVIRONMENT: Literal["development", "production", "testing"] = "development"
    APP_DEBUG: bool = False

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
