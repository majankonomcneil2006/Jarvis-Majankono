"""
Business Module - MALAWI AI
AI tools for Malawian business: registration, taxes, market insights.
"""

import logging

logger = logging.getLogger(__name__)

def register_business(business_name: str, business_type: str) -> str:
    """Provide steps for registering a business in Malawi."""
    logger.info(f"Business module: registering {business_name} ({business_type}).")
    return f"To register {business_name} as {business_type}, visit the Registrar of Companies."