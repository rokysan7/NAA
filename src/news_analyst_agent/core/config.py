from functools import lru_cache
from typing import Literal
from pydantic import Field, PostgresDsn, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_env: Literal["development", "production", "test"] = "development"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    database_url: PostgresDsn | None = None

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_user: str = "nna"
    postgres_password: str = Field(default="nna_password", repr=False)
    postgres_db: str = "nna"

    @computed_field
    @property
    def sqlalchemy_url(self) -> str:
        if self.database_url is not None:
            return str(self.database_url)
        return (
            f"postgresql+psycopg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
