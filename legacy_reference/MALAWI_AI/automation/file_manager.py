"""
File Manager - Automation Module
Handles file system operations: read, write, delete, organize.
"""

import logging
import os
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class FileManager:
    """Performs file system operations safely."""

    def __init__(self, base_path: str = "."):
        self.logger = logging.getLogger(__name__)
        self.base_path = os.path.abspath(base_path)
        self.logger.info(f"File Manager initialized (base: {self.base_path}).")

    def read_file(self, file_path: str) -> Optional[str]:
        """Read and return file contents."""
        try:
            full_path = os.path.join(self.base_path, file_path)
            with open(full_path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            self.logger.error(f"Failed to read {file_path}: {e}")
            return None

    def write_file(self, file_path: str, content: str) -> bool:
        """Write content to a file."""
        try:
            full_path = os.path.join(self.base_path, file_path)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content)
            self.logger.info(f"Wrote file: {file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to write {file_path}: {e}")
            return False

    def delete_file(self, file_path: str) -> bool:
        """Delete a file."""
        try:
            full_path = os.path.join(self.base_path, file_path)
            if os.path.exists(full_path):
                os.remove(full_path)
                self.logger.info(f"Deleted file: {file_path}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"Failed to delete {file_path}: {e}")
            return False

    def list_files(self, directory: str = ".") -> List[str]:
        """List files in a directory."""
        try:
            full_path = os.path.join(self.base_path, directory)
            return os.listdir(full_path)
        except Exception as e:
            self.logger.error(f"Failed to list {directory}: {e}")
            return []

    def create_directory(self, dir_path: str) -> bool:
        """Create a directory."""
        try:
            full_path = os.path.join(self.base_path, dir_path)
            os.makedirs(full_path, exist_ok=True)
            self.logger.info(f"Created directory: {dir_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to create directory {dir_path}: {e}")
            return False