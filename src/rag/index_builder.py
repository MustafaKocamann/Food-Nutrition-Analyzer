"""LlamaIndex-based index builder for local nutrition documents."""

import logging
from pathlib import Path
from typing import Any
from src.core.exceptions import RAGError, DataFileError
from src.utils.file_loader import read_text_file

logger = logging.getLogger("food_nutrition_analyzer.rag.index_builder")

# NOTE: For full production-ready semantic search using Google Gemini,
# you must install the following integration packages:
#   pip install llama-index-llms-gemini llama-index-embeddings-gemini
#
# If they are installed, LlamaIndex can be configured with:
#   from llama_index.llms.gemini import Gemini
#   from llama_index.embeddings.gemini import GeminiEmbedding
#   from llama_index.core import Settings
#
#   Settings.llm = Gemini(model="models/gemini-3.5-flash", api_key=GOOGLE_API_KEY)
#   Settings.embed_model = GeminiEmbedding(model_name="models/text-embedding-004", api_key=GOOGLE_API_KEY)

try:
    from llama_index.core import Document, VectorStoreIndex
    LLAMA_INDEX_AVAILABLE = True
except ImportError:
    LLAMA_INDEX_AVAILABLE = False
    logger.warning(
        "LlamaIndex is not fully available or installed. "
        "RAG will fall back to simple keyword matching retrieval."
    )


class IndexBuilder:
    """Manages ingestion and Vector Index construction using LlamaIndex."""

    def __init__(self, data_path: Path) -> None:
        """Initializes the IndexBuilder.

        Args:
            data_path: Path to the local nutrition text file.
        """
        self.data_path = data_path

    def build_index(self) -> Any:
        """Builds a VectorStoreIndex from the local text file.

        Returns:
            VectorStoreIndex: The initialized LlamaIndex vector store index.

        Raises:
            RAGError: If LlamaIndex is unavailable or indexing fails.
        """
        if not LLAMA_INDEX_AVAILABLE:
            raise RAGError(
                "Cannot build VectorStoreIndex because LlamaIndex is not available. "
                "Please run: pip install llama-index llama-index-embeddings-gemini"
            )

        try:
            logger.info(f"Loading document data from {self.data_path}")
            content = read_text_file(self.data_path)
            
            # Wrap raw string into LlamaIndex Document
            doc = Document(text=content, metadata={"source": str(self.data_path.name)})
            
            logger.info("Building LlamaIndex VectorStoreIndex...")
            index = VectorStoreIndex.from_documents([doc])
            return index
        except DataFileError as e:
            raise RAGError(f"Failed to load documents for indexing: {e}") from e
        except Exception as e:
            raise RAGError(f"LlamaIndex build failed: {e}") from e
