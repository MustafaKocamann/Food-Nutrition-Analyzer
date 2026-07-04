"""FastAPI application for Food Nutrition Analyzer API."""

import logging
from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel

from src.core.config import settings
from src.core.exceptions import FoodNutritionAnalyzerError
from src.core.logging import setup_logging
from src.llm.gemini_client import GeminiClient
from src.rag.retriever import NutritionRetriever
from src.schemas.nutrition import NutritionRequest, NutritionResponse
from src.services.nutrition_service import NutritionService

# Configure logging according to global settings
logger = setup_logging(settings.logging.level)

# Initialize FastAPI App
app = FastAPI(
    title="Food Nutrition Analyzer API",
    version=settings.app.version,
    description="Professional API for AI-powered nutritional calculations and semantic queries.",
)


def get_nutrition_service() -> NutritionService:
    """Dependency injection factory to construct the nutrition service.

    Raises:
        HTTPException: 500 error if application initialization or secrets check fails.
    """
    try:
        settings.validate_secrets()

        llm_client = GeminiClient(
            api_key=settings.google_api_key,
            model=settings.llm.model,
            temperature=settings.llm.temperature,
            max_output_tokens=settings.llm.max_output_tokens,
            fallback_models=settings.llm.fallback_models,
            retry_attempts=settings.llm.retry_attempts,
            retry_delay_seconds=settings.llm.retry_delay_seconds,
        )

        retriever = NutritionRetriever(
            data_path=settings.nutrition_data_path,
            top_k=settings.rag.top_k,
            use_llama_index=settings.rag.enabled,
        )

        return NutritionService(llm_client=llm_client, retriever=retriever)
    except FoodNutritionAnalyzerError as e:
        logger.error(f"Service initialization failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"System Configuration Error: {e}",
        )


class TextAnalysisResult(BaseModel):
    """Wrapper model representing unstructured text analysis response."""
    query: str
    analysis: str


@app.get("/health", status_code=status.HTTP_200_OK)
def health_check() -> dict[str, str]:
    """Endpoint representing API availability and configuration status."""
    return {
        "status": "healthy",
        "app": settings.app.name,
        "version": settings.app.version,
    }


@app.post("/api/v1/analyze", response_model=TextAnalysisResult)
def analyze_text(
    request: NutritionRequest,
    service: NutritionService = Depends(get_nutrition_service),
) -> TextAnalysisResult:
    """Endpoint executing general food analysis returning markdown text response."""
    try:
        logger.info(f"API post request received: '{request.query}'")
        analysis = service.analyze(request.query)
        return TextAnalysisResult(query=request.query, analysis=analysis)
    except FoodNutritionAnalyzerError as e:
        logger.error(f"Analysis failed in service layer: {e}")
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e)
        )
    except Exception as e:
        logger.critical(f"Unhandled server error in route: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected server error occurred.",
        )


@app.post("/api/v1/analyze-structured", response_model=NutritionResponse)
def analyze_structured(
    request: NutritionRequest,
    service: NutritionService = Depends(get_nutrition_service),
) -> NutritionResponse:
    """Endpoint executing structured food analysis returning validated Pydantic JSON."""
    try:
        logger.info(f"API structured post request received: '{request.query}'")
        response = service.analyze_structured(request.query)
        return response
    except FoodNutritionAnalyzerError as e:
        logger.error(f"Structured analysis failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e)
        )
    except Exception as e:
        logger.critical(f"Unhandled server error in route: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected server error occurred.",
        )
