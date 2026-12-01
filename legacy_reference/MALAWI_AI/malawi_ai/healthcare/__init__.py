"""
Healthcare Module - MALAWI AI
AI tools for Malawian health: symptom info, clinic locator, medicine guidance.
"""

import logging

logger = logging.getLogger(__name__)

DISCLAIMER = "I am an AI, not a doctor. Always consult a qualified health professional."

def get_health_info(condition: str) -> str:
    """Provide general health information (not medical advice)."""
    logger.info(f"Healthcare module: info for {condition}.")
    return f"{DISCLAIMER}\nGeneral info about {condition}: Please visit a nearby health center."