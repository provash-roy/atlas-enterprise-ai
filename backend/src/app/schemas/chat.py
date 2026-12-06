from uuid import UUID
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    conversation_id: UUID | None = None
    question: str = Field(min_length=1, max_length=5000)

class SourceSchema(BaseModel):
    document_id: UUID
    filename: str
    page_number: int | None = None
    chunk_id: str
    relevance_score: float | None = None

class ChatResponse(BaseModel):
    conversation_id: UUID
    message_id: UUID
    answer: str
    sources: list[SourceSchema]