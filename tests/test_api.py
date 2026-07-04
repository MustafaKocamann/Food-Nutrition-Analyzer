"""FastAPI Endpoint unit tests."""

from unittest.mock import MagicMock
import pytest
from fastapi.testclient import TestClient

from src.api.app_api import app, get_nutrition_service
from src.schemas.nutrition import FoodPairing, HealthScore, MacroNutrients, NutritionResponse

# Initialize the test client
client = TestClient(app)


def test_health_check() -> None:
    """Verifies the health check endpoint returns 200 and correct status metadata."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert "version" in response.json()


def test_analyze_text() -> None:
    """Verifies that the /api/v1/analyze route responds with expected analysis markdown."""
    # 1. Setup mock service
    mock_service = MagicMock()
    mock_service.analyze.return_value = "Mocked Beslenme Analizi (Markdown)"

    # 2. Register mock override
    app.dependency_overrides[get_nutrition_service] = lambda: mock_service

    # 3. Request
    response = client.post("/api/v1/analyze", json={"query": "elma"})

    # 4. Assertions
    assert response.status_code == 200
    assert response.json() == {
        "query": "elma",
        "analysis": "Mocked Beslenme Analizi (Markdown)",
    }
    mock_service.analyze.assert_called_once_with("elma")

    # 5. Cleanup
    app.dependency_overrides.clear()


def test_analyze_structured() -> None:
    """Verifies the /api/v1/analyze-structured route extracts correct Pydantic response payloads."""
    # 1. Setup mock service
    mock_service = MagicMock()
    mock_response = NutritionResponse(
        food_name="Elma",
        health_score=HealthScore(
            score=95, reasoning="Lifli ve antioksidan zengini"
        ),
        macros=MacroNutrients(
            protein=0.3,
            carbohydrate=14.0,
            fat=0.2,
            fiber=2.4,
            calories=52.0,
        ),
        vitamins_and_minerals=["Vitamin C", "Potasyum"],
        health_benefits=[
            "Sindirim sistemini destekler",
            "Kalp sagligina iyi gelir",
        ],
        warnings=["Cekirdekleri tuketilmemelidir"],
        pairings=[
            FoodPairing(
                food_item="Fistik Ezmesi", reason="Protein emilimini artirir"
            )
        ],
        detailed_analysis="Elma detayli analizi.",
    )
    mock_service.analyze_structured.return_value = mock_response

    # 2. Register mock override
    app.dependency_overrides[get_nutrition_service] = lambda: mock_service

    # 3. Request
    response = client.post("/api/v1/analyze-structured", json={"query": "elma"})

    # 4. Assertions
    assert response.status_code == 200
    data = response.json()
    assert data["food_name"] == "Elma"
    assert data["health_score"]["score"] == 95
    assert data["macros"]["calories"] == 52.0
    assert data["vitamins_and_minerals"] == ["Vitamin C", "Potasyum"]
    mock_service.analyze_structured.assert_called_once_with("elma")

    # 5. Cleanup
    app.dependency_overrides.clear()


def test_validation_constraints() -> None:
    """Verifies that queries shorter than Pydantic min_length criteria are rejected with 422."""
    # Short query under 2 characters
    response = client.post("/api/v1/analyze", json={"query": "a"})
    assert response.status_code == 422
