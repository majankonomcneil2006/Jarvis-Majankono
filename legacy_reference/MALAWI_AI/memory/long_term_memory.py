"""
Long Term Memory - Memory Module
Persistent storage of facts, preferences, and user data.
"""

import logging
import json
import os
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class LongTermMemory:
    """Persistent key-value storage for user facts and preferences."""

    def __init__(self, storage_path: str = "database/long_term_memory.json"):
        self.logger = logging.getLogger(__name__)
        self.storage_path = storage_path
        self.data: Dict[str, Any] = {}
        self._load()
        self.logger.info("Long Term Memory initialized.")

    def _load(self):
        """Load memory from disk."""
        try:
            if os.path.exists(self.storage_path):
                with open(self.storage_path, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
                self.logger.info("Long term memory loaded from disk.")
            else:
                self.logger.info("No existing memory file. Starting fresh.")
        except Exception as e:
            self.logger.error(f"Failed to load memory: {e}")
            self.data = {}

    def _save(self):
        """Save memory to disk."""
        try:
            os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
            with open(self.storage_path, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
            self.logger.info("Long term memory saved to disk.")
        except Exception as e:
            self.logger.error(f"Failed to save memory: {e}")

    def remember(self, key: str, value: Any) -> bool:
        """Store a fact or preference."""
        try:
            self.data[key] = value
            self._save()
            self.logger.info(f"Remembered: {key}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to remember {key}: {e}")
            return False

    def recall(self, key: str) -> Optional[Any]:
        """Retrieve a stored fact."""
        return self.data.get(key)

    def forget(self, key: str) -> bool:
        """Remove a stored fact."""
        try:
            if key in self.data:
                del self.data[key]
                self._save()
                self.logger.info(f"Forgot: {key}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"Failed to forget {key}: {e}")
            return False

    def list_keys(self) -> list:
        """List all stored keys."""
        return list(self.data.keys())