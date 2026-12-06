from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict

class DocumentUploadRequest(BaseModel):
    filename: str
    content_type: str
    file_size: int

class DocumentUploadResponse(BaseModel):
    document_id: UUID
    upload_url: str
    s3_key: str
    expires_in: int

class DocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    filename: str
    file_type: str
    file_size: int
    status: str
    chunk_count: int
    created_at: datetime