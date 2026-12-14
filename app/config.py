from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "MEA BOKO SUPER AI"
    app_env: str = "development"
    debug: bool = False

    # Provider credentials are read only by the server. Never expose them in API responses.
    openai_api_key: str | None = None
    xai_api_key: str | None = None

    # Existing Supabase project configuration; no database migration is performed yet.
    supabase_url: str | None = None
    supabase_anon_key: str | None = None
    supabase_service_role_key: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
