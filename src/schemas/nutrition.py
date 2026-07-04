"""Pydantic schemas for food nutrition requests, responses, and metrics."""

from pydantic import BaseModel, Field


class NutritionRequest(BaseModel):
    """Schema representing a nutrition analysis request."""

    query: str = Field(
        ...,
        description="The food item or nutrition question to analyze.",
        min_length=2,
    )


class MacroNutrients(BaseModel):
    """Estimated macro-nutrient values per serving."""

    protein: float = Field(
        default=0.0, description="Estimated protein content in grams (g)."
    )
    carbohydrate: float = Field(
        default=0.0, description="Estimated carbohydrate content in grams (g)."
    )
    fat: float = Field(
        default=0.0, description="Estimated fat content in grams (g)."
    )
    fiber: float = Field(
        default=0.0, description="Estimated fiber content in grams (g)."
    )
    calories: float = Field(
        default=0.0, description="Estimated energy content in kilocalories (kcal)."
    )


class FoodPairing(BaseModel):
    """A recommended food item to pair with the analyzed item."""

    food_item: str = Field(..., description="Name of the food item to pair.")
    reason: str = Field(
        ..., description="Description of why this pairing is beneficial."
    )


class HealthScore(BaseModel):
    """Calculated health score of the food item."""

    score: int = Field(
        ...,
        description="General health rating score, from 1 (unhealthy) to 100 (very healthy).",
        ge=1,
        le=100,
    )
    reasoning: str = Field(
        ..., description="Reasoning behind the given health score."
    )


class NutritionResponse(BaseModel):
    """Structured response object containing complete nutrition analysis data."""

    food_name: str = Field(..., description="Name of the food analyzed.")
    health_score: HealthScore = Field(
        ..., description="Overall health score and explanation."
    )
    macros: MacroNutrients = Field(
        ..., description="Estimated macro nutrient values."
    )
    vitamins_and_minerals: list[str] = Field(
        default_factory=list,
        description="List of key vitamins and minerals present.",
    )
    health_benefits: list[str] = Field(
        default_factory=list,
        description="Core health advantages and benefits.",
    )
    warnings: list[str] = Field(
        default_factory=list,
        description="Safety alerts, limitations, or allergen warnings.",
    )
    pairings: list[FoodPairing] = Field(
        default_factory=list,
        description="Recommended synergistic food pairings.",
    )
    detailed_analysis: str = Field(
        ..., description="Comprehensive markdown analysis text from the LLM."
    )
