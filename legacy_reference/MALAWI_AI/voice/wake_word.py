"""
Wake Word - Voice Module
Detects wake words to activate the AI assistant.
"""

import logging
from typing import Optional, Callable

logger = logging.getLogger(__name__)


class WakeWordDetector:
    """Listens continuously for a wake word to activate the assistant."""

    def __init__(self, wake_word: str = "jarvis", sensitivity: float = 0.5):
        self.logger = logging.getLogger(__name__)
        self.wake_word = wake_word.lower()
        self.sensitivity = sensitivity
        self.callback: Optional[Callable] = None
        self.logger.info(f"Wake Word Detector initialized (wake word: '{wake_word}').")

    def listen_for_wake_word(self) -> bool:
        """
        Continuously listen for the wake word.

        Returns:
            True if wake word detected.
        """
        try:
            self.logger.info(f"Listening for wake word: '{self.wake_word}'...")
            # Placeholder: integrate with porcupine or similar
            return False
        except Exception as e:
            self.logger.error(f"Wake word detection error: {e}")
            return False

    def set_callback(self, callback: Callable):
        """Set a callback function to execute when wake word is detected."""
        self.callback = callback

    def set_wake_word(self, wake_word: str):
        """Change the wake word."""
        self.wake_word = wake_word.lower()
        self.logger.info(f"Wake word changed to: '{self.wake_word}'")