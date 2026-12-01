"""
Intent Engine - Core Module
Classifies user input into intent categories.
"""

import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)


class IntentEngine:
    """Classifies user utterances into intent categories."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.intent_patterns = {
            "general_query": ["what", "who", "when", "where", "why", "how", "tell me"],
            "task": ["do", "make", "create", "open", "run", "execute", "start"],
            "query_knowledge": ["search", "find", "lookup", "know about", "information"],
        }
        self.logger.info("Intent Engine initialized.")

    def classify_intent(self, text: str) -> Dict[str, Any]:
        """
        Classify the intent of a user's text input.

        Args:
            text: User input string.

        Returns:
            Dictionary with intent type and confidence score.
        """
        try:
            text_lower = text.lower()
            best_intent = "general_query"
            best_confidence = 0.1

            for intent_type, keywords in self.intent_patterns.items():
                matches = sum(1 for kw in keywords if kw in text_lower)
                if matches > 0:
                    confidence = min(matches / len(keywords) + 0.5, 0.95)
                    if confidence > best_confidence:
                        best_confidence = confidence
                        best_intent = intent_type

            result = {
                "type": best_intent,
                "confidence": best_confidence,
                "text": text
            }

            self.logger.info(f"Classified intent: {best_intent} (confidence: {best_confidence:.2f})")
            return result

        except Exception as e:
            self.logger.error(f"Intent classification error: {e}")
            return {"type": "general_query", "confidence": 0.0, "text": text, "error": str(e)}

    def add_pattern(self, intent_type: str, keywords: list):
        """Add custom keywords for an intent type."""
        if intent_type not in self.intent_patterns:
            self.intent_patterns[intent_type] = []
        self.intent_patterns[intent_type].extend(keywords)