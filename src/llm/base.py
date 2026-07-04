"""Abstract base class definition for LLM providers."""

from abc import ABC, abstractmethod
from pydantic import BaseModel


class LLMProvider(ABC):
    """Interface for interacting with LLM providers."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generates content based on a given prompt string.

        Args:
            prompt: Text prompt to submit to the language model.

        Returns:
            str: Generated text response from the model.

        Raises:
            LLMProviderError: If the provider fails to generate a response.
        """
        pass

    @abstractmethod
    def generate_structured(self, prompt: str, response_schema: type[BaseModel]) -> str:
        """Generates structured content matching the provided Pydantic schema.

        Args:
            prompt: Text prompt to submit to the language model.
            response_schema: The Pydantic model class defining target structure.

        Returns:
            str: JSON string output that matches the schema structure.

        Raises:
            LLMProviderError: If the provider fails to generate or conform to the schema.
        """
        pass
