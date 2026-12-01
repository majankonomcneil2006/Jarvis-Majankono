"""
Conversation Memory - Memory Module
Manages short-term conversation context and history.
"""

import logging
from typing import Any, Dict, List, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class ConversationMemory:
    """Stores recent conversation turns for context awareness."""

    def __init__(self, max_turns: int = 50):
        self.logger = logging.getLogger(__name__)
        self.max_turns = max_turns
        self.history: List[Dict[str, Any]] = []
        self.logger.info(f"Conversation Memory initialized (max_turns: {max_turns}).")

    def add_turn(self, user_input: str, ai_response: str, metadata: Optional[Dict] = None) -> bool:
        """
        Add a conversation turn to history.

        Args:
            user_input: What the user said.
            ai_response: How the AI responded.
            metadata: Optional extra data (intent, confidence, etc.).

        Returns:
            True if added successfully.
        """
        try:
            turn = {
                "timestamp": datetime.now().isoformat(),
                "user_input": user_input,
                "ai_response": ai_response,
                "metadata": metadata or {}
            }
            self.history.append(turn)
            if len(self.history) > self.max_turns:
                self.history = self.history[-self.max_turns:]
            self.logger.info("Added conversation turn.")
            return True
        except Exception as e:
            self.logger.error(f"Failed to add turn: {e}")
            return False

    def get_history(self, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """Retrieve conversation history."""
        if limit:
            return self.history[-limit:]
        return self.history.copy()

    def clear(self):
        """Clear conversation history."""
        self.history.clear()
        self.logger.info("Conversation history cleared.")

    def get_context(self) -> str:
        """Format recent history as context string for the model."""
        recent = self.history[-5:] if self.history else []
        context_parts = []
        for turn in recent:
            context_parts.append(f"User: {turn['user_input']}\nAI: {turn['ai_response']}")
        return "\n".join(context_parts)