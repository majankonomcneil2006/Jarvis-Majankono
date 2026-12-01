"""
Government Module - MALAWI AI
AI tools for interacting with Malawian government services.
"""

import logging

logger = logging.getLogger(__name__)

SERVICES = ["passport", "national_id", "voter_registration", "tax_clearance"]

def get_service_info(service: str) -> str:
    """Provide information about a government service."""
    logger.info(f"Government module: info for {service}.")
    return f"Information about {service}: Please visit the relevant government office."