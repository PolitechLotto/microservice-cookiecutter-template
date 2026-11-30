from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Read from environment variables (case-insensitive), e.g. DATABASE_URL.

    In Docker Compose the values come from the repo's .env file.
    """

    model_config = SettingsConfigDict(extra="ignore")

    database_url: str = (
        "postgresql+asyncpg://{{ cookiecutter.project_slug }}:{{ cookiecutter.project_slug }}@localhost:5432/{{ cookiecutter.project_slug }}"
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
