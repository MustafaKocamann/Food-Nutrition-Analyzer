from __future__ import annotations

import time
from typing import Sequence

from google import genai
from google.genai import types
from loguru import logger
from pydantic import BaseModel

from src.core.exceptions import LLMProviderError
from src.llm.base import LLMProvider


class GeminiClient(LLMProvider):
    """Production-ready Gemini client with retry and fallback model support.

    Conforms to the LLMProvider interface, supporting both standard text
    and Pydantic-structured JSON outputs.
    """

    def __init__(
        self,
        api_key: str,
        model: str,
        temperature: float = 0.3,
        max_output_tokens: int = 1400,
        fallback_models: Sequence[str] | None = None,
        retry_attempts: int = 3,
        retry_delay_seconds: int = 2,
    ) -> None:
        """Initializes the Gemini client.

        Args:
            api_key: Google Gemini API key.
            model: Active Gemini model name.
            temperature: Creative controls.
            max_output_tokens: Response token limits.
            fallback_models: List of model strings to fall back to on failure.
            retry_attempts: Execution retry threshold for temporary API failures.
            retry_delay_seconds: Seconds baseline to delay between retries.
        """
        if not api_key:
            raise LLMProviderError("Google API key is missing.")

        self.client = genai.Client(api_key=api_key)
        self.model = model
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens
        self.fallback_models = list(fallback_models or [])
        self.retry_attempts = retry_attempts
        self.retry_delay_seconds = retry_delay_seconds

    def generate(self, prompt: str) -> str:
        """Generate text using Gemini with retry and fallback model support."""
        if not prompt.strip():
            raise LLMProviderError("Prompt cannot be empty.")

        models_to_try = [self.model, *self.fallback_models]
        last_error: Exception | None = None

        for model_name in models_to_try:
            logger.info("Trying Gemini model: {}", model_name)

            for attempt in range(1, self.retry_attempts + 1):
                try:
                    response = self.client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=self.temperature,
                            top_p=0.9,
                            max_output_tokens=self.max_output_tokens,
                            system_instruction=(
                                "You are a careful nutrition assistant. "
                                "You provide educational nutrition information, "
                                "not medical advice."
                            ),
                        ),
                    )

                    if not response or not getattr(response, "text", None):
                        raise LLMProviderError(
                            f"Gemini returned an empty response with model: {model_name}"
                        )

                    logger.info(
                        "Gemini response generated successfully with model: {}",
                        model_name,
                    )

                    return response.text.strip()

                except Exception as exc:
                    last_error = exc
                    error_message = str(exc).lower()

                    is_temporary_error = any(
                        keyword in error_message
                        for keyword in [
                            "high demand",
                            "try again later",
                            "temporarily",
                            "unavailable",
                            "overloaded",
                            "rate limit",
                            "quota",
                            "429",
                            "503",
                        ]
                    )

                    logger.warning(
                        "Gemini request failed. model={}, attempt={}/{}, error={}",
                        model_name,
                        attempt,
                        self.retry_attempts,
                        exc,
                    )

                    if attempt < self.retry_attempts and is_temporary_error:
                        sleep_seconds = self.retry_delay_seconds * attempt
                        logger.info(
                            "Temporary Gemini error detected. Retrying in {} seconds...",
                            sleep_seconds,
                        )
                        time.sleep(sleep_seconds)
                        continue

                    break

            logger.warning("Switching to next fallback model if available.")

        raise LLMProviderError(
            f"All Gemini models failed. Last error: {last_error}"
        )

    def generate_structured(
        self, prompt: str, response_schema: type[BaseModel]
    ) -> str:
        """Generate structured JSON matching Pydantic schemas with fallback & retry support."""
        if not prompt.strip():
            raise LLMProviderError("Prompt cannot be empty.")

        models_to_try = [self.model, *self.fallback_models]
        last_error: Exception | None = None

        for model_name in models_to_try:
            logger.info("Trying structured Gemini model: {}", model_name)

            for attempt in range(1, self.retry_attempts + 1):
                try:
                    response = self.client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=self.temperature,
                            top_p=0.9,
                            max_output_tokens=self.max_output_tokens,
                            response_mime_type="application/json",
                            response_schema=response_schema,
                            system_instruction=(
                                "You are a careful nutrition assistant. "
                                "You provide educational nutrition information "
                                "in structured JSON format."
                            ),
                        ),
                    )

                    if not response or not getattr(response, "text", None):
                        raise LLMProviderError(
                            f"Gemini returned empty response for structured request with model: {model_name}"
                        )

                    logger.info(
                        "Gemini structured response generated successfully with model: {}",
                        model_name,
                    )

                    return response.text.strip()

                except Exception as exc:
                    last_error = exc
                    error_message = str(exc).lower()

                    is_temporary_error = any(
                        keyword in error_message
                        for keyword in [
                            "high demand",
                            "try again later",
                            "temporarily",
                            "unavailable",
                            "overloaded",
                            "rate limit",
                            "quota",
                            "429",
                            "503",
                        ]
                    )

                    logger.warning(
                        "Structured Gemini request failed. model={}, attempt={}/{}, error={}",
                        model_name,
                        attempt,
                        self.retry_attempts,
                        exc,
                    )

                    if attempt < self.retry_attempts and is_temporary_error:
                        sleep_seconds = self.retry_delay_seconds * attempt
                        logger.info(
                            "Temporary Gemini error detected. Retrying in {} seconds...",
                            sleep_seconds,
                        )
                        time.sleep(sleep_seconds)
                        continue

                    break

            logger.warning("Switching to next fallback model if available.")

        raise LLMProviderError(
            f"All Gemini models failed for structured generation. Last error: {last_error}"
        )