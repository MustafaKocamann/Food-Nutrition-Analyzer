"""FastAPI entry point runner."""

from src.api.app_api import app

# This allows running: uvicorn api:app --reload
__all__ = ["app"]
