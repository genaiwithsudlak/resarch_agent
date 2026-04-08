"""Short-term memory using conversation buffer."""

from typing import List, Dict, Any
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, BaseMessageChunk


class ShortTermMemory:
    """Short-term memory using conversation buffer."""

    def __init__(self, k: int = 10):
        """Initialize short-term memory.

        Args:
            k: Number of previous messages to retain
        """
        self.k = k
        self._messages: List[BaseMessage] = []

    def add_message(self, message: BaseMessage) -> None:
        """Add a message to the conversation buffer."""
        self._messages.append(message)
        # Keep only the last k messages
        if len(self._messages) > self.k:
            self._messages = self._messages[-self.k:]

    def add_user_message(self, text: str) -> None:
        """Add a user message."""
        self.add_message(HumanMessage(content=text))

    def add_ai_message(self, text: str) -> None:
        """Add an AI message."""
        self.add_message(AIMessage(content=text))

    def get_messages(self) -> List[BaseMessage]:
        """Get all messages."""
        return self._messages

    def clear(self) -> None:
        """Clear the conversation buffer."""
        self._messages = []

    def to_messages(self) -> List[BaseMessage]:
        """Convert to LangChain message format."""
        return self._messages

    def get_recent_messages(self) -> List[BaseMessage]:
        """Get recent messages for context."""
        return self._messages[-self.k:]
