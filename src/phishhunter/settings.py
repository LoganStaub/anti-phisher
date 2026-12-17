"""Runtime settings. API keys are read from the environment or a local .env file."""

from __future__ import annotations

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Optional API keys. Without them the tool runs offline-only checks."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    vt_api_key: SecretStr | None = None
    urlhaus_auth_key: SecretStr | None = None


def get_settings() -> Settings:
    """Load settings fresh from the environment and .env."""
    return Settings()
