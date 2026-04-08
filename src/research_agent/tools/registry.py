"""Tool registry for auto-discovery and management."""

from typing import Callable, List
from dataclasses import dataclass
from langchain.tools import BaseTool


@dataclass
class ToolSpec:
    """Specification for a tool."""

    name: str
    description: str
    function: Callable
    input_schema: dict
    output_schema: dict


class ToolRegistry:
    """Registry for managing agent tools."""

    _tools: dict[str, BaseTool] = {}

    @classmethod
    def register(cls, tool: BaseTool) -> None:
        """Register a tool with the registry."""
        cls._tools[tool.name] = tool

    @classmethod
    def get_tool(cls, name: str) -> BaseTool:
        """Get a registered tool by name."""
        if name not in cls._tools:
            raise ValueError(f"Tool '{name}' not found in registry")
        return cls._tools[name]

    @classmethod
    def list_tools(cls) -> List[BaseTool]:
        """List all registered tools."""
        return list(cls._tools.values())

    @classmethod
    def get_tool_descriptions(cls) -> str:
        """Get formatted descriptions of all tools."""
        return "\n".join([f"- {tool.name}: {tool.description}" for tool in cls._tools.values()])


def auto_discover_tools() -> List[BaseTool]:
    """Auto-discover tools from the tools module."""
    # This will be populated as tools are implemented
    return []
