"""Business service class orchestrating LLM generation and RAG retrieval."""

from loguru import logger
from pydantic import BaseModel
from src.core.exceptions import LLMProviderError, NutritionAnalysisError
from src.llm.base import LLMProvider
from src.llm.prompts import build_nutrition_prompt
from src.rag.retriever import NutritionRetriever
from src.schemas.nutrition import NutritionResponse


class NutritionService:
    """Orchestrates nutrition analysis by querying context and generating LLM responses."""

    def __init__(
        self, llm_client: LLMProvider, retriever: NutritionRetriever
    ) -> None:
        """Initializes the NutritionService with its dependencies.

        Args:
            llm_client: The LLM client implementation.
            retriever: The retrieval helper for fetching nutrition facts.
        """
        self.llm_client = llm_client
        self.retriever = retriever

    def analyze(self, query: str) -> str:
        """Retrieves context, builds the prompt, calls the LLM, and returns analysis.

        Args:
            query: The nutrition-related query or food item.

        Returns:
            str: Markdown formatted nutrition analysis.

        Raises:
            NutritionAnalysisError: If LLM generation or retrieval operations fail.
        """
        if not query or not query.strip():
            raise NutritionAnalysisError("Lütfen analiz etmek istediğin besini yaz.")

        try:
            logger.info(f"Starting nutrition analysis for query: '{query}'")

            # Fetch relevant nutrition data chunks
            retrieved_context = None
            try:
                retrieved_context = self.retriever.retrieve_context(query)
                logger.info("Successfully fetched relevant local context.")
            except Exception as e:
                logger.warning(
                    f"RAG retrieval failed: {e}. Proceeding with general LLM knowledge."
                )

            # Build system-aligned prompt
            prompt = build_nutrition_prompt(query, retrieved_context)

            # Call LLM provider
            logger.info("Dispatching prompt to LLM provider client.")
            response = self.llm_client.generate(prompt)

            logger.info("Nutrition analysis completed successfully.")
            return response

        except LLMProviderError as exc:
            logger.exception("LLM provider failed.")
            return (
                "## Geçici Model Yoğunluğu\n\n"
                "Şu anda Gemini modeli yüksek talep nedeniyle cevap üretemedi. "
                "Bu genellikle geçici bir durumdur.\n\n"
                "Lütfen birkaç saniye sonra tekrar dene. "
                "Eğer fallback model yapılandırıldıysa sistem otomatik olarak diğer modeli deneyecektir."
            )
        except Exception as exc:
            logger.exception("Nutrition analysis failed.")
            raise NutritionAnalysisError(
                f"Nutrition analysis failed: {exc}"
            ) from exc
        
    async def analyze_async(self, query: str) -> str:
        """Asynchronous wrapper for analyze. (For future async scalability)"""
        # Simply run the synchronous logic in this iteration
        return self.analyze(query)

    def analyze_structured(self, query: str) -> NutritionResponse:
        """Analyzes a food item and returns structured validated JSON.

        Args:
            query: User's food analysis query.

        Returns:
            NutritionResponse: Standardized response object.

        Raises:
            NutritionAnalysisError: If extraction fails.
        """
        clean_query = query.strip() if query else ""
        if not clean_query:
            raise NutritionAnalysisError("The input query cannot be empty.")

        try:
            logger.info(f"Starting structured nutrition analysis for: '{clean_query}'")

            # Fetch relevant data
            retrieved_context = None
            try:
                retrieved_context = self.retriever.retrieve_context(clean_query)
            except Exception as e:
                logger.warning(f"RAG retrieval failed: {e}")

            # Prompt
            prompt = build_nutrition_prompt(clean_query, retrieved_context)

            # Request structured output matching NutritionResponse
            logger.info("Dispatching structured prompt to LLM provider client.")
            json_response = self.llm_client.generate_structured(prompt, NutritionResponse)

            logger.info("Successfully received structured response. Validating...")
            validated = NutritionResponse.model_validate_json(json_response)
            return validated

        except LLMProviderError as e:
            logger.error(f"LLM Structured generate failed: {e}")
            raise NutritionAnalysisError(f"LLM Provider failed structured analysis: {e}") from e
        except Exception as e:
            logger.error(f"Structured analysis parsing failed: {e}")
            raise NutritionAnalysisError(f"Structured analysis failed: {e}") from e
