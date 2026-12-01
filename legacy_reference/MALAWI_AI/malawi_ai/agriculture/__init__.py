"""
Agriculture Module - MALAWI AI
AI tools for Malawian agriculture: crop advice, weather, market prices.
"""

import logging

logger = logging.getLogger(__name__)

SUPPORTED_CROPS = ["maize", "tobacco", "tea", "sugar", "cassava", "beans", "groundnuts"]

def get_crop_advice(crop: str, region: str) -> str:
    """Provide basic farming advice for a crop in a region."""
    logger.info(f"Providing agriculture advice for {crop} in {region}.")
    return f"Advice for growing {crop} in {region}: Consult local extension officer."