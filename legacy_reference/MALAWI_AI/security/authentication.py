"""
Authentication - Security Module
Handles user login, session management, and identity verification.
"""

import logging
from typing import Any, Dict, Optional
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class AuthenticationManager:
    """Manages user authentication and sessions."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.users: Dict[str, Dict[str, Any]] = {}
        self.sessions: Dict[str, Dict[str, Any]] = {}
        self.logger.info("Authentication Manager initialized.")

    def register_user(self, username: str, password_hash: str, role: str = "user") -> bool:
        """Register a new user."""
        try:
            if username in self.users:
                self.logger.warning(f"User {username} already exists.")
                return False
            self.users[username] = {
                "password_hash": password_hash,
                "role": role,
                "created_at": datetime.now().isoformat()
            }
            self.logger.info(f"Registered user: {username}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to register user {username}: {e}")
            return False

    def authenticate(self, username: str, password_hash: str) -> Optional[str]:
        """
        Authenticate a user and return a session token.

        Args:
            username: User's login name.
            password_hash: Hashed password.

        Returns:
            Session token string or None if authentication fails.
        """
        try:
            user = self.users.get(username)
            if user and user["password_hash"] == password_hash:
                token = f"session_{username}_{datetime.now().timestamp()}"
                self.sessions[token] = {
                    "username": username,
                    "created_at": datetime.now().isoformat(),
                    "expires_at": (datetime.now() + timedelta(hours=24)).isoformat()
                }
                self.logger.info(f"User {username} authenticated.")
                return token
            self.logger.warning(f"Failed authentication for {username}.")
            return None
        except Exception as e:
            self.logger.error(f"Authentication error: {e}")
            return None

    def validate_session(self, token: str) -> bool:
        """Check if a session token is valid."""
        session = self.sessions.get(token)
        if not session:
            return False
        expires_at = datetime.fromisoformat(session["expires_at"])
        return datetime.now() < expires_at

    def logout(self, token: str) -> bool:
        """Invalidate a session token."""
        if token in self.sessions:
            del self.sessions[token]
            self.logger.info("User logged out.")
            return True
        return False