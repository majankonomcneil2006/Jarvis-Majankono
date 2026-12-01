"""
Education Module - MALAWI AI
AI tools for Malawian education: curriculum support, tutoring, exams.
"""

import logging

logger = logging.getLogger(__name__)

SUPPORTED_LEVELS = ["primary", "secondary", "tertiary"]

def get_lesson_summary(subject: str, level: str = "primary") -> str:
    """Return a lesson summary for a subject at a given level."""
    logger.info(f"Education module: {subject} at {level} level.")
    return f"Lesson summary for {subject} ({level}) is being prepared."