"""Credentials management for Python Template Repo."""

from dotenv import find_dotenv
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings


class Credentials(BaseSettings):
    """Application credentials loaded from environment variables."""

    api_key: SecretStr | None = Field(None, alias="PYTHON_TEMPLATE_REPO_API_KEY")
    database_url: SecretStr | None = Field(None, alias="DATABASE_URL")

    model_config = {
        "env_file": find_dotenv(),
        "env_file_encoding": "utf-8",
        "case_sensitive": False,
        "extra": "ignore",
    }


credentials = Credentials.model_validate({})

__all__ = ["Credentials", "credentials"]
