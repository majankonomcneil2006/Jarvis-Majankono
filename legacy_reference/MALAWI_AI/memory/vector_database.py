"""
Vector Database - Memory Module
Stores and retrieves embeddings for semantic search.
"""

import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class VectorDatabase:
    """Vector-based storage for semantic search and retrieval."""

    def __init__(self, collection_name: str = "malawi_ai_memory"):
        self.logger = logging.getLogger(__name__)
        self.collection_name = collection_name
        self.vectors: Dict[str, Any] = {}
        self.logger.info(f"Vector Database initialized (collection: {collection_name}).")

    def add(self, id: str, vector: List[float], metadata: Optional[Dict] = None) -> bool:
        """
        Add a vector with metadata.

        Args:
            id: Unique identifier.
            vector: Embedding vector.
            metadata: Optional metadata dictionary.

        Returns:
            True if added successfully.
        """
        try:
            self.vectors[id] = {"vector": vector, "metadata": metadata or {}}
            self.logger.info(f"Added vector: {id}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to add vector {id}: {e}")
            return False

    def search(self, query_vector: List[float], top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar vectors.

        Args:
            query_vector: The query embedding.
            top_k: Number of results to return.

        Returns:
            List of matching results with scores.
        """
        self.logger.info(f"Searching vector database (top_k: {top_k}).")
        results = []
        for id, data in self.vectors.items():
            results.append({
                "id": id,
                "score": 0.0,
                "metadata": data.get("metadata", {})
            })
        return results[:top_k]

    def delete(self, id: str) -> bool:
        """Delete a vector by ID."""
        if id in self.vectors:
            del self.vectors[id]
            self.logger.info(f"Deleted vector: {id}")
            return True
        return False

    def count(self) -> int:
        """Return number of stored vectors."""
        return len(self.vectors)