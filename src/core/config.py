"""Central configuration management for Food Nutrition Analyzer."""

import os
from pathlib import Path
from typing import Any
import yaml
from dotenv import load_dotenv
from pydantic import BaseModel, Field

from src.core.exceptions import AppConfigError

# Load environment variables from .env
load_dotenv()


class AppSettings(BaseModel):
    """Application-specific metadata settings."""
    name: str = "Food Nutrition Analyzer"
    version: str = "0.1.0"


class LLMSettings(BaseModel):
    """Configuration for the LLM providers."""
    provider: str = "gemini"
    model: str = "gemini-3.5-flash"
    fallback_models: list[str] = Field(default_factory=list)
    temperature: float = 0.3
    max_output_tokens: int = 1400
    retry_attempts: int = 3
    retry_delay_seconds: int = 2


class PathSettings(BaseModel):
    """Configuration of relative directories and files."""
    data_dir: str = "data"
    nutrition_data: str = "data/nutrition_data.txt"


class LoggingSettings(BaseModel):
    """Logging level config."""
    level: str = "INFO"


class RAGSettings(BaseModel):
    """Configuration for Retrieval-Augmented Generation retrieval."""
    enabled: bool = True
    top_k: int = 5


class Config(BaseModel):
    """Master configuration class validating all application settings."""
    app: AppSettings = Field(default_factory=AppSettings)
    llm: LLMSettings = Field(default_factory=LLMSettings)
    paths: PathSettings = Field(default_factory=PathSettings)
    logging: LoggingSettings = Field(default_factory=LoggingSettings)
    rag: RAGSettings = Field(default_factory=RAGSettings)
    google_api_key: str = ""

    @property
    def project_root(self) -> Path:
        """Absolute path to the project root directory."""
        return Path(__file__).resolve().parent.parent.parent

    @property
    def data_directory(self) -> Path:
        """Absolute path to the data folder."""
        return self.project_root / self.paths.data_dir

    @property
    def nutrition_data_path(self) -> Path:
        """Absolute path to the local nutrition text file."""
        return self.project_root / self.paths.nutrition_data

    def validate_secrets(self) -> None:
        """Validates that necessary API secrets are configured correctly.

        Raises:
            AppConfigError: If a required secret is missing for the active LLM provider.
        """
        if self.llm.provider == "gemini" and not self.google_api_key:
            raise AppConfigError(
                "GOOGLE_API_KEY is not set. Please add it to your .env file."
            )


def load_config() -> Config:
    """Loads settings from config/config.yaml and binds environment secrets.

    Returns:
        Config: Configured and validated Config settings object.

    Raises:
        AppConfigError: If config.yaml is invalid or validation fails.
    """
    project_root = Path(__file__).resolve().parent.parent.parent
    config_yaml_path = project_root / "config" / "config.yaml"

    config_data: dict[str, Any] = {}
    if config_yaml_path.exists():
        try:
            with open(config_yaml_path, "r", encoding="utf-8") as f:
                loaded = yaml.safe_load(f)
                if isinstance(loaded, dict):
                    config_data = loaded
        except Exception as e:
            raise AppConfigError(f"Failed to read config.yaml: {e}") from e

    # Inject variables from OS environment / .env
    config_data["google_api_key"] = os.getenv("GOOGLE_API_KEY", "")

    try:
        return Config(**config_data)
    except Exception as e:
        raise AppConfigError(f"Configuration schema validation failed: {e}") from e


# Global application configuration object
settings = load_config()
