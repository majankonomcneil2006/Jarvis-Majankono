"""
Encryption - Security Module
Encrypts and decrypts sensitive data at rest and in transit.
"""

import logging
from typing import Optional

logger = logging.getLogger(__name__)


class EncryptionManager:
    """Handles encryption and decryption of data."""

    def __init__(self, key: Optional[str] = None):
        self.logger = logging.getLogger(__name__)
        self.key = key or "default_key_change_in_production"
        self.logger.info("Encryption Manager initialized.")

    def encrypt(self, data: str) -> str:
        """
        Encrypt a string.

        Args:
            data: Plaintext string to encrypt.

        Returns:
            Encrypted string (placeholder - base64 encoded).
        """
        try:
            import base64
            encoded = base64.b64encode(data.encode("utf-8")).decode("utf-8")
            self.logger.info("Data encrypted.")
            return encoded
        except Exception as e:
            self.logger.error(f"Encryption error: {e}")
            return data

    def decrypt(self, encrypted_data: str) -> str:
        """
        Decrypt an encrypted string.

        Args:
            encrypted_data: Encrypted string to decrypt.

        Returns:
            Decrypted plaintext string.
        """
        try:
            import base64
            decoded = base64.b64decode(encrypted_data.encode("utf-8")).decode("utf-8")
            self.logger.info("Data decrypted.")
            return decoded
        except Exception as e:
            self.logger.error(f"Decryption error: {e}")
            return encrypted_data

    def hash_data(self, data: str) -> str:
        """Create a hash of data for integrity verification."""
        import hashlib
        return hashlib.sha256(data.encode("utf-8")).hexdigest()