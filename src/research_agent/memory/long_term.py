"""Long-term memory using vector store."""

from pathlib import Path
from typing import List, Optional
import faiss
import numpy as np


class LongTermMemory:
    """Long-term memory using FAISS vector store.

    This is a simplified version that will be fully implemented in Phase 4.
    For now, it provides a stub interface for the agent to work with.
    """

    def __init__(self, index_path: str = "data/faiss_index/long_term"):
        """Initialize long-term memory.

        Args:
            index_path: Path to save/load FAISS index
        """
        self.index_path = Path(index_path)
        self.index_path.parent.mkdir(parents=True, exist_ok=True)

        # Initialize FAISS index (dimension will be set when embedding model is ready)
        self.dimension = 384
        self.index = faiss.IndexFlatL2(self.dimension)

        # Storage for chunks and metadata
        self.chunks: List[str] = []
        self.metadata: List[dict] = []

        # Load existing index if available
        self._load()

    def _load(self) -> None:
        """Load existing index and metadata."""
        if (self.index_path / "index.faiss").exists():
            self.index = faiss.read_index(str(self.index_path / "index.faiss"))
        if (self.index_path / "chunks.npy").exists():
            self.chunks = list(np.load(str(self.index_path / "chunks.npy"), allow_pickle=True))
        if (self.index_path / "metadata.npy").exists():
            self.metadata = list(np.load(str(self.index_path / "metadata.npy"), allow_pickle=True))

    def save(self) -> None:
        """Save index and data to disk."""
        faiss.write_index(self.index, str(self.index_path / "index.faiss"))
        np.save(str(self.index_path / "chunks.npy"), np.array(self.chunks, dtype=object))
        np.save(str(self.index_path / "metadata.npy"), np.array(self.metadata))

    def add(self, text: str, metadata: Optional[dict] = None) -> None:
        """Add a document to memory.

        Args:
            text: Document text
            metadata: Optional metadata
        """
        self.chunks.append(text)
        self.metadata.append(metadata or {})

    def search(self, query: str, k: int = 5) -> List[dict]:
        """Search for similar documents.

        Args:
            query: Search query
            k: Number of results

        Returns:
            List of matching documents with metadata
        """
        # For now, return empty results - RAG will be implemented in Phase 4
        return []

    def clear(self) -> None:
        """Clear all memory."""
        self.chunks = []
        self.metadata = []
        self.save()
