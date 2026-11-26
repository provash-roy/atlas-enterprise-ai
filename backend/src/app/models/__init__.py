def main() -> None:
    print("Hello from backend!")
from app.models.base import Base, TimestampMixin, UUIDMixin
from app.models.user import User, UserRole
from app.models.document import Document, DocumentStatus
from app.models.ingestion_job import IngestionJob, IngestionJobStatus
from app.models.conversation import Conversation, ConversationStatus
from app.models.message import Message, MessageRole

__all__ = [
    "Base",
    "UUIDMixin",
    "TimestampMixin",
    "User",
    "UserRole",
    "Document",
    "DocumentStatus",
    "IngestionJob",
    "IngestionJobStatus",
    "Conversation",
    "ConversationStatus",
    "Message",
    "MessageRole",
]
