"""
Permissions - Security Module
Manages access control and permissions for AI capabilities.
"""

import logging
from typing import Any, Dict, List, Set

logger = logging.getLogger(__name__)


class PermissionManager:
    """Controls what actions the AI is allowed to perform."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.permissions: Dict[str, Set[str]] = {}
        self.default_permissions: Set[str] = {
            "read_file", "speak", "listen", "search_knowledge"
        }
        self.logger.info("Permission Manager initialized.")

    def grant_permission(self, user_id: str, permission: str) -> bool:
        """Grant a permission to a user."""
        try:
            if user_id not in self.permissions:
                self.permissions[user_id] = set()
            self.permissions[user_id].add(permission)
            self.logger.info(f"Granted {permission} to {user_id}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to grant permission: {e}")
            return False

    def revoke_permission(self, user_id: str, permission: str) -> bool:
        """Revoke a permission from a user."""
        try:
            if user_id in self.permissions:
                self.permissions[user_id].discard(permission)
                self.logger.info(f"Revoked {permission} from {user_id}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"Failed to revoke permission: {e}")
            return False

    def check_permission(self, user_id: str, permission: str) -> bool:
        """Check if a user has a specific permission."""
        user_perms = self.permissions.get(user_id, self.default_permissions)
        return permission in user_perms

    def list_permissions(self, user_id: str) -> List[str]:
        """List all permissions for a user."""
        return list(self.permissions.get(user_id, self.default_permissions))