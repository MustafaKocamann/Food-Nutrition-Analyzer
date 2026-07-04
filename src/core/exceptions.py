"""Custom exceptions for the Food Nutrition Analyzer application."""

class FoodNutritionAnalyzerError(Exception):
    """Base exception class for all errors in the Food Nutrition Analyzer."""
    pass


class AppConfigError(FoodNutritionAnalyzerError):
    """Raised when there is an issue with application configuration or setup."""
    pass


class LLMProviderError(FoodNutritionAnalyzerError):
    """Raised when an LLM provider encounters an error during execution."""
    pass


class NutritionAnalysisError(FoodNutritionAnalyzerError):
    """Raised when errors occur in the business logic of the nutrition service."""
    pass


class RAGError(FoodNutritionAnalyzerError):
    """Raised when RAG index building, document loading, or retrieval fails."""
    pass


class DataFileError(FoodNutritionAnalyzerError):
    """Raised when operations on local nutrition data files fail."""
    pass
