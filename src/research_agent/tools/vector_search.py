"""Vector search tool using FAISS."""

from typing import List, Optional
from langchain.tools import tool


@tool
def vector_search(query: str, k: int = 5) -> str:
    """Search for similar content using vector embeddings.

    Args:
        query: Search query
        k: Number of results to return

    Returns:
        Search results as formatted text
    """
    # This tool requires initialization with a retriever
    # It will be set when the tool is used in the agent
    return "Vector search not initialized. Please configure the retriever first."


def create_vector_search_tool() -> tool:
    """Create a vector search tool instance."""
    return vector_search
