"""Request and response schemas for the API."""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class QueryRequest(BaseModel):
    """Request schema for query endpoint."""

    query: str
    max_iterations: Optional[int] = 10


class QueryResponse(BaseModel):
    """Response schema for query endpoint."""

    status: str
    result: Optional[str] = None
    intermediate_steps: List[Dict[str, Any]] = []
    error: Optional[str] = None


class UploadRequest(BaseModel):
    """Request schema for upload endpoint."""

    file_path: str
    document_id: Optional[str] = None


class UploadResponse(BaseModel):
    """Response schema for upload endpoint."""

    status: str
    message: str
    chunks_indexed: int = 0


class HistoryResponse(BaseModel):
    """Response schema for history endpoint."""

    messages: List[Dict[str, str]] = []


class NotesResponse(BaseModel):
    """Response schema for notes endpoint."""

    notes: List[Dict[str, str]] = []


class HealthResponse(BaseModel):
    """Response schema for health endpoint."""

    status: str = "healthy"
    version: str = "0.1.0"
