from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
    )

    app_name: str = Field(default="DevSecOps Pipeline Lab", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    app_host: str = Field(default="127.0.0.1", alias="APP_HOST")
    app_port: int = Field(default=8000, alias="APP_PORT")
    app_version: str = Field(default="0.1.0", alias="APP_VERSION")
    enable_metrics: bool = Field(default=True, alias="ENABLE_METRICS")
    enable_docs: bool = Field(default=True, alias="ENABLE_DOCS")
    service_owner: str = Field(default="platform-team", alias="SERVICE_OWNER")
    security_contact: str = Field(default="security@example.com", alias="SECURITY_CONTACT")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
