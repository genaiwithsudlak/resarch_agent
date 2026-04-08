"""API routes for the research agent."""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any

from src.research_agent.api.schemas import (
    QueryRequest,
    QueryResponse,
    UploadRequest,
    UploadResponse,
    HistoryResponse,
    NotesResponse,
    HealthResponse,
)

router = APIRouter(prefix="/api/v1", tags=["research-agent"])


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse()


@router.post("/query", response_model=QueryResponse)
async def query_endpoint(request: QueryRequest):
    """Submit a research query.

    Args:
        request: Query request with max_iterations

    Returns:
        QueryResponse with result or error
    """
    # TODO: Implement query processing
    raise HTTPException(status_code=501, detail="Query endpoint not yet implemented")


@router.post("/upload", response_model=UploadResponse)
async def upload_endpoint(request: UploadRequest):
    """Upload a document for RAG indexing.

    Args:
        request: Upload request with file_path

    Returns:
        UploadResponse with indexing info
    """
    # TODO: Implement document upload
    raise HTTPException(status_code=501, detail="Upload endpoint not yet implemented")


@router.get("/history", response_model=HistoryResponse)
async def get_history():
    """Get conversation history.

    Returns:
        HistoryResponse with messages
    """
    # TODO: Implement history retrieval
    raise HTTPException(status_code=501, detail="History endpoint not yet implemented")


@router.get("/notes", response_model=NotesResponse)
async def get_notes():
    """List saved notes and reports.

    Returns:
        NotesResponse with note list
    """
    # TODO: Implement notes listing
    raise HTTPException(status_code=501, detail="Notes endpoint not yet implemented")
