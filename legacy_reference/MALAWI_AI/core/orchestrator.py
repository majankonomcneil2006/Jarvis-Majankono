"""
Orchestrator - Core Module
Coordinates requests between different AI components.
"""

import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class Orchestrator:
    """Central orchestrator that routes requests to appropriate components."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.logger.info("Orchestrator initialized.")

    def process_request(self, text: str, intent: Dict[str, Any]) -> str:
        """
        Process a user request based on classified intent.

        Args:
            text: The user's input text.
            intent: Classified intent dictionary from IntentEngine.

        Returns:
            A response string to be spoken back to the user.
        """
        try:
            intent_type = intent.get("type", "general")
            confidence = intent.get("confidence", 0.0)

            self.logger.info(f"Processing intent: {intent_type} (confidence: {confidence})")

            # Route based on intent type
            if intent_type == "general_query":
                return self._handle_general_query(text)
            elif intent_type == "task":
                return self._handle_task(text)
            elif intent_type == "query_knowledge":
                return self._handle_knowledge_query(text)
            else:
                return self._handle_general_query(text)

        except Exception as e:
            self.logger.error(f"Error processing request: {e}")
            return "I'm sorry, I encountered an error processing your request."

    def _handle_general_query(self, text: str) -> str:
        """Handle general knowledge queries."""
        return f"I received your query: '{text}'. Let me process that for you."

    def _handle_task(self, text: str) -> str:
        """Handle task execution requests."""
        return f"I will help you with the task: '{text}'."

    def _handle_knowledge_query(self, text: str) -> str:
        """Handle knowledge base queries."""
        return f"Searching knowledge base for: '{text}'."

    def delegate(self, component: str, action: str, data: Any = None) -> Any:
        """Delegate a specific action to a component."""
        self.logger.info(f"Delegating {action} to {component}")
        return {"status": "delegated", "component": component, "action": action}