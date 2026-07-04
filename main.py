"""Command Line Interface (CLI) entry point for the Food Nutrition Analyzer."""

import argparse
import sys
from src.core.config import settings
from src.core.exceptions import FoodNutritionAnalyzerError
from src.core.logging import setup_logging
from src.llm.gemini_client import GeminiClient
from src.rag.retriever import NutritionRetriever
from src.services.nutrition_service import NutritionService


def main() -> None:
    """Parses command-line arguments and triggers food nutrition analysis."""
    # 1. Initialize Logging
    logger = setup_logging(settings.logging.level)
    logger.info(f"Initializing {settings.app.name} CLI tool (v{settings.app.version})")

    # 2. Parse Arguments
    parser = argparse.ArgumentParser(
        description="CLI tool to analyze food nutrients using Gemini & local RAG files."
    )
    parser.add_argument(
        "query",
        type=str,
        nargs="?",
        help="Nutrition question or food item (e.g., 'Compare banana and avocado nutritionally').",
    )
    args = parser.parse_args()

    if not args.query:
        print("\n[Hata] Lütfen analiz edilmesini istediğiniz bir yiyecek adı veya beslenme sorusu girin.", file=sys.stderr)
        print('Örnek: python main.py "Hangi meyveler potasyum açısından zengindir?"\n', file=sys.stderr)
        sys.exit(1)

    query = args.query

    try:
        # 3. Validate credentials and settings
        settings.validate_secrets()

        # 4. Inject dependencies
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

        service = NutritionService(llm_client=llm_client, retriever=retriever)

        # 5. Run service logic
        print(f"\nSorgulanıyor: '{query}'...")
        print("Lütfen bekleyin...\n")

        analysis = service.analyze(query)

        print("====================== ANALİZ SONUCU ======================")
        print(analysis)
        print("===========================================================")

    except FoodNutritionAnalyzerError as e:
        logger.error(f"Application error: {e}")
        print(f"\n[Hata] {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        logger.critical(f"Unhandled crash: {e}", exc_info=True)
        print(f"\n[Kritik Hata] Beklenmedik bir hata oluştu: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
