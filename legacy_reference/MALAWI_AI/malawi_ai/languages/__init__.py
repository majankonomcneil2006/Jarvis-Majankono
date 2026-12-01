"""
Languages Module - MALAWI AI
Support for Malawian languages: Chichewa, Chitumbuka, Chiyao, and others.
"""

import logging

logger = logging.getLogger(__name__)

SUPPORTED_LANGUAGES = ["chichewa", "chitumbuka", "chiyao", "chilomwe", "chitonga", "english"]

def translate(text: str, target_lang: str = "chichewa") -> str:
    """Translate text to a Malawian language."""
    logger.info(f"Translating to {target_lang}: {text[:30]}...")
    return text  # Placeholder for translation logic

def get_phrase(phrase_key: str, language: str = "chichewa") -> str:
    """Return a common phrase in the specified language."""
    phrases = {
        "greeting": {
            "chichewa": "Moni!",
            "chitumbuka": "Moni!",
            "chiyao": "Moni!",
            "english": "Hello!"
        },
        "thank_you": {
            "chichewa": "Zikomo!",
            "chitumbuka": "Zikomo!",
            "chiyao": "Zikomo!",
            "english": "Thank you!"
        }
    }
    return phrases.get(phrase_key, {}).get(language, phrase_key)