"""File manager tool for reading/writing notes and reports."""

import os
from pathlib import Path
from typing import Optional
from langchain.tools import tool


@tool
def file_manager(operation: str, file_path: str, content: Optional[str] = None) -> str:
    """Read and write files for notes and reports.

    Args:
        operation: "read" or "write"
        file_path: Path to the file
        content: Content to write (required for write operation)

    Returns:
        Result of the operation
    """
    path = Path(file_path)

    if operation == "read":
        if not path.exists():
            return f"Error: File '{file_path}' not found"
        try:
            return path.read_text()
        except Exception as e:
            return f"Error reading file: {str(e)}"

    elif operation == "write":
        if content is None:
            return "Error: Content is required for write operation"
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            return f"Successfully wrote to '{file_path}'"
        except Exception as e:
            return f"Error writing file: {str(e)}"

    else:
        return f"Error: Unknown operation '{operation}'"


def create_file_manager_tool() -> tool:
    """Create a file manager tool instance."""
    return file_manager
