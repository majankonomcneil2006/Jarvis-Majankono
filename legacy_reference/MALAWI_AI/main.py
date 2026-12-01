"""
MALAWI AI - Main Entry Point
An AI assistant specialized for Malawi's needs across multiple sectors.
"""

from core.orchestrator import Orchestrator
from core.intent_engine import IntentEngine
from core.model_manager import ModelManager
from core.task_planner import TaskPlanner
from core.reasoning import ReasoningEngine

from intelligence.language_model import LanguageModel
from intelligence.vision_model import VisionModel
from intelligence.coding_model import CodingModel
from intelligence.knowledge_engine import KnowledgeEngine

from voice.speech_recognition import SpeechRecognition
from voice.speech_generation import SpeechGeneration
from voice.wake_word import WakeWordDetector
from voice.audio_manager import AudioManager

from memory.conversation_memory import ConversationMemory
from memory.long_term_memory import LongTermMemory
from memory.vector_database import VectorDatabase
from memory.knowledge_retrieval import KnowledgeRetrieval

from automation.file_manager import FileManager
from automation.application_manager import ApplicationManager
from automation.browser_manager import BrowserManager
from automation.task_executor import TaskExecutor

from security.permissions import PermissionManager
from security.authentication import AuthenticationManager
from security.audit_logs import AuditLogger
from security.encryption import EncryptionManager

import logging
import sys
import os

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join('database', 'malawi_ai.log')),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


class MALAWIAI:
    """Main MALAWI AI System orchestrator."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.logger.info("Initializing MALAWI AI System...")

        # Initialize core components
        self.orchestrator = Orchestrator()
        self.intent_engine = IntentEngine()
        self.model_manager = ModelManager()
        self.task_planner = TaskPlanner()
        self.reasoning_engine = ReasoningEngine()

        # Initialize intelligence components
        self.language_model = LanguageModel()
        self.vision_model = VisionModel()
        self.coding_model = CodingModel()
        self.knowledge_engine = KnowledgeEngine()

        # Initialize voice components
        self.speech_recognition = SpeechRecognition()
        self.speech_generation = SpeechGeneration()
        self.wake_word_detector = WakeWordDetector()
        self.audio_manager = AudioManager()

        # Initialize memory components
        self.conversation_memory = ConversationMemory()
        self.long_term_memory = LongTermMemory()
        self.vector_database = VectorDatabase()
        self.knowledge_retrieval = KnowledgeRetrieval()

        # Initialize automation components
        self.file_manager = FileManager()
        self.application_manager = ApplicationManager()
        self.browser_manager = BrowserManager()
        self.task_executor = TaskExecutor()

        # Initialize security components
        self.permission_manager = PermissionManager()
        self.authentication_manager = AuthenticationManager()
        self.audit_logger = AuditLogger()
        self.encryption_manager = EncryptionManager()

        self.logger.info("MALAWI AI System initialized successfully.")

    def run(self):
        """Start the MALAWI AI system."""
        self.logger.info("MALAWI AI is running. Say 'Jarvis' to wake up.")
        try:
            while True:
                if self.wake_word_detector.listen_for_wake_word():
                    self.logger.info("Wake word detected!")
                    audio = self.speech_recognition.listen()
                    if audio:
                        text = self.speech_recognition.transcribe(audio)
                        intent = self.intent_engine.classify_intent(text)
                        response = self.orchestrator.process_request(text, intent)
                        self.speech_generation.speak(response)
        except KeyboardInterrupt:
            self.logger.info("Shutting down MALAWI AI System...")
        finally:
            self.shutdown()

    def shutdown(self):
        """Graceful shutdown of the system."""
        self.logger.info("MALAWI AI System shutdown complete.")


if __name__ == "__main__":
    ai = MALAWIAI()
    ai.run()