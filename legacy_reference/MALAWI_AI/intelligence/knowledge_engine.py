"""
Knowledge Engine - Intelligence Module
Manages domain-specific knowledge, especially for Malawi contexts.
"""

import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class KnowledgeEngine:
    """Stores and retrieves structured knowledge across domains."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.knowledge_base: Dict[str, Any] = {}
        self.logger.info("Knowledge Engine initialized.")

    def add_knowledge(self, domain: str, key: str, value: Any) -> bool:
        """
        Add a piece of knowledge to the base.

        Args:
            domain: Knowledge domain (e.g., agriculture, health).
            key: Unique key for the knowledge.
            value: The knowledge value.

        Returns:
            True if added successfully.
        """
        try:
            if domain not in self.knowledge_base:
                self.knowledge_base[domain] = {}
            self.knowledge_base[domain][key] = value
            self.logger.info(f"Added knowledge: {domain}/{key}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to add knowledge: {e}")
            return False

    def query(self, domain: str, key: str) -> Optional[Any]:
        """Retrieve knowledge by domain and key."""
        return self.knowledge_base.get(domain, {}).get(key)

    def search(self, query_text: str) -> List[Dict[str, Any]]:
        """Search the knowledge base for matching entries."""
        self.logger.info(f"Searching knowledge: {query_text}")
        results = []
        for domain, entries in self.knowledge_base.items():
            for key, value in entries.items():
                if query_text.lower() in key.lower() or query_text.lower() in str(value).lower():
                    results.append({"domain": domain, "key": key, "value": value})
        return results

    def list_domains(self) -> List[str]:
        """List all knowledge domains."""
        return list(self.knowledge_base.keys())