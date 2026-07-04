"""Retriever implementation with LlamaIndex and local keyword-matching fallbacks."""

import logging
import re
from pathlib import Path
from typing import Any
from src.core.exceptions import RAGError, DataFileError
from src.utils.file_loader import read_text_file

logger = logging.getLogger("food_nutrition_analyzer.rag.retriever")

try:
    from llama_index.core import VectorStoreIndex
    LLAMA_INDEX_AVAILABLE = True
except ImportError:
    LLAMA_INDEX_AVAILABLE = False


class NutritionRetriever:
    """Manages document retrieval from local sources, supporting LlamaIndex and keyword fallback."""

    def __init__(self, data_path: Path, top_k: int = 5, use_llama_index: bool = False) -> None:
        """Initializes the NutritionRetriever.

        Args:
            data_path: Path to the nutrition facts database file.
            top_k: Number of relevant paragraphs/documents to retrieve.
            use_llama_index: True to attempt semantic search via LlamaIndex.
        """
        self.data_path = data_path
        self.top_k = top_k
        self.use_llama_index = use_llama_index and LLAMA_INDEX_AVAILABLE
        self.index = None

    def set_index(self, index: Any) -> None:
        """Sets the LlamaIndex VectorStoreIndex for semantic queries.

        Args:
            index: A LlamaIndex VectorStoreIndex object.
        """
        self.index = index
        self.use_llama_index = True

    def retrieve_context(self, query: str) -> str:
        """Retrieves matching nutritional text context based on the user query.

        Args:
            query: User's nutrition-related query or food name.

        Returns:
            str: Retrieved text chunks formatted as context.
        """
        if self.use_llama_index and self.index is not None:
            try:
                logger.info(f"Retrieving context using LlamaIndex semantic search for: '{query}'")
                query_engine = self.index.as_query_engine(similarity_top_k=self.top_k)
                response = query_engine.query(query)
                return str(response)
            except Exception as e:
                logger.warning(
                    f"LlamaIndex semantic retrieval failed: {e}. "
                    "Falling back to keyword-based retrieval."
                )

        # Keyword matching fallback retrieval
        return self._keyword_retrieve(query)

    def _keyword_retrieve(self, query: str) -> str:
        """A simple, robust fallback keyword search over nutrition_data.txt.

        Args:
            query: The user query.

        Returns:
            str: Paragraphs containing matching terms, sorted by frequency.
        """
        logger.info(f"Retrieving context using keyword matcher fallback for: '{query}'")

        try:
            content = read_text_file(self.data_path)
        except DataFileError as e:
            logger.error(f"Cannot retrieve context: {e}")
            return f"[Uyarı: Yerel veri dosyası yüklenemedi: {e}]"

        # Split document content by paragraphs (double newlines)
        paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]

        # Tokenize query: lowercase, remove punctuation, extract alphanumeric terms
        terms = re.findall(r"\w+", query.lower())

        # Clean terms: filter out common English/Turkish stop words
        stop_words = {
            "what", "which", "are", "rich", "in", "high", "healthy", "for", "and", "compare",
            "is", "a", "an", "the", "of", "to", "how", "does", "support", "with",
            "ne", "nedir", "nelerdir", "hangisi", "hangileri", "ve", "ile", "için", "olan",
            "zengin", "yüksek", "kıyasla", "karşılaştır", "sağlıklı", "gıdalar", "yiyecekler"
        }
        search_terms = [t for t in terms if t not in stop_words and len(t) > 1]

        if not search_terms:
            # If no specific terms remain (e.g. short query), use all query words
            search_terms = [t for t in terms if len(t) > 1]

        logger.debug(f"Processed search terms for keyword matching: {search_terms}")

        matched_paragraphs = []
        for p in paragraphs:
            score = 0
            p_lower = p.lower()
            for term in search_terms:
                # Count matches for each keyword
                score += p_lower.count(term)
            if score > 0:
                matched_paragraphs.append((score, p))

        # Sort paragraphs by score descending
        matched_paragraphs.sort(key=lambda x: x[0], reverse=True)

        # Slice top_k paragraphs
        top_matches = matched_paragraphs[:self.top_k]

        if not top_matches:
            # If no matches were found, return first few sentences as default or empty
            return (
                "Yerel veritabanında bu yiyecek ile ilgili doğrudan bir eşleşme bulunamadı. "
                "Genel analiz yapılacaktır."
            )

        # Concatenate matches with formatting
        context_parts = []
        for score, text in top_matches:
            context_parts.append(text)

        warning_comment = (
            "<!-- Not: Bu veri yerel anahtar kelime eşleştirme algoritması (fallback) "
            "ile getirilmiştir. -->\n"
        )
        return warning_comment + "\n\n".join(context_parts)
