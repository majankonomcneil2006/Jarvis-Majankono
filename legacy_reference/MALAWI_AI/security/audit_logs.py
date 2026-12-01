"""
Audit Logs - Security Module
Records security-relevant events for accountability and review.
"""

import logging
import json
import os
from datetime import datetime
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class AuditLogger:
    """Logs system actions for audit and compliance."""

    def __init__(self, log_path: str = "database/audit_logs.json"):
        self.logger = logging.getLogger(__name__)
        self.log_path = log_path
        self.logs: List[Dict[str, Any]] = []
        self._load()
        self.logger.info("Audit Logger initialized.")

    def _load(self):
        """Load existing audit logs from disk."""
        try:
            if os.path.exists(self.log_path):
                with open(self.log_path, "r", encoding="utf-8") as f:
                    self.logs = json.load(f)
        except Exception as e:
            self.logger.error(f"Failed to load audit logs: {e}")
            self.logs = []

    def _save(self):
        """Save audit logs to disk."""
        try:
            os.makedirs(os.path.dirname(self.log_path), exist_ok=True)
            with open(self.log_path, "w", encoding="utf-8") as f:
                json.dump(self.logs, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self.logger.error(f"Failed to save audit logs: {e}")

    def log_event(self, event_type: str, user_id: str, details: Dict[str, Any]) -> bool:
        """
        Record an audit event.

        Args:
            event_type: Type of event (e.g., "login", "file_access").
            user_id: User associated with the event.
            details: Additional event details.

        Returns:
            True if logged successfully.
        """
        try:
            event = {
                "timestamp": datetime.now().isoformat(),
                "event_type": event_type,
                "user_id": user_id,
                "details": details
            }
            self.logs.append(event)
            self._save()
            self.logger.info(f"Audit event: {event_type} by {user_id}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to log event: {e}")
            return False

    def get_logs(self, user_id: Optional[str] = None, event_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieve audit logs with optional filtering."""
        results = self.logs
        if user_id:
            results = [l for l in results if l["user_id"] == user_id]
        if event_type:
            results = [l for l in results if l["event_type"] == event_type]
        return results

    def clear_logs(self) -> bool:
        """Clear all audit logs."""
        try:
            self.logs.clear()
            self._save()
            self.logger.info("Audit logs cleared.")
            return True
        except Exception as e:
            self.logger.error(f"Failed to clear logs: {e}")
            return False