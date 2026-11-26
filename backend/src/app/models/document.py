import enum
import uuid

from sqlalchemy import (
    String, BigInteger, Integer, Text,
    ForeignKey, Enum
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, UUIDMixin, TimestampMixin


class DocumentStatus(str, enum.Enum):
    PENDING = "pending"
    UPLOADING = "uploading"
    PROCESSING = "processing"
    INDEXED = "indexed"
    FAILED = "failed"
    DELETING = "deleting"


class Document(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "documents"

    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    filename: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    s3_key: Mapped[str] = mapped_column(
        String(500), unique=True, nullable=False
    )

    file_type: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger, nullable=False
    )

    checksum: Mapped[str | None] = mapped_column(
        String(64), nullable=True
    )

    status: Mapped[DocumentStatus] = mapped_column(
        Enum(DocumentStatus),
        default=DocumentStatus.PENDING,
        index=True,
    )

    chunk_count: Mapped[int] = mapped_column(
        Integer, default=0
    )

    pinecone_namespace: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    error_message: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )