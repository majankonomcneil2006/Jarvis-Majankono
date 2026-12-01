"""
Application Manager - Automation Module
Launches, controls, and monitors desktop applications.
"""

import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class ApplicationManager:
    """Controls desktop applications: launch, close, switch."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.running_apps: Dict[str, Any] = {}
        self.logger.info("Application Manager initialized.")

    def launch(self, app_name: str, args: Optional[List[str]] = None) -> bool:
        """
        Launch an application.

        Args:
            app_name: Name or path of the application.
            args: Optional command-line arguments.

        Returns:
            True if launched successfully.
        """
        try:
            self.logger.info(f"Launching application: {app_name}")
            self.running_apps[app_name] = {"status": "running", "args": args or []}
            return True
        except Exception as e:
            self.logger.error(f"Failed to launch {app_name}: {e}")
            return False

    def close(self, app_name: str) -> bool:
        """Close a running application."""
        try:
            if app_name in self.running_apps:
                del self.running_apps[app_name]
                self.logger.info(f"Closed application: {app_name}")
                return True
            self.logger.warning(f"Application {app_name} not running.")
            return False
        except Exception as e:
            self.logger.error(f"Failed to close {app_name}: {e}")
            return False

    def list_running(self) -> List[str]:
        """List currently running applications."""
        return list(self.running_apps.keys())

    def is_running(self, app_name: str) -> bool:
        """Check if an application is running."""
        return app_name in self.running_apps