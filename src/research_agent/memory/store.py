"""Unified memory interface."""

from typing import List, Optional
from src.research_agent.memory.short_term import ShortTermMemory
from src.research_agent.memory.long_term import LongTermMemory


class MemoryStore:
    """Unified interface for short-term and long-term memory."""

    def __init__(self, short_term_k: int = 10, index_path: str = "data/faiss_index/long_term"):
        """Initialize memory store.

        Args:
            short_term_k: Window size for short-term memory
            index_path: Path for long-term memory index
        """
        self.short_term = ShortTermMemory(k=short_term_k)
        self.long_term = LongTermMemory(index_path=index_path)

    def save(self, text: str, metadata: Optional[dict] = None, long_term: bool = True) -> None:
        """Save content to memory.

        Args:
            text: Content to save
            metadata: Optional metadata
            long_term: Whether to also save to long-term memory
        """
        if long_term:
            self.long_term.add(text, metadata)

    def recall(self, query: str, k: int = 5) -> List[dict]:
        """Recall relevant information.

        Args:
            query: Query to recall
            k: Number of results

        Returns:
            List of relevant memories
        """
        return self.long_term.search(query, k)

    def clear(self, short_term: bool = True, long_term: bool = False) -> None:
        """Clear memory.

        Args:
            short_term: Clear short-term memory
            long_term: Clear long-term memory
        """
        if short_term:
            self.short_term.clear()
        if long_term:
            self.long_term.clear()
