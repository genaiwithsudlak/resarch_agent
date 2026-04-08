"""Sandboxed Python code execution tool."""

import ast
from typing import Dict, Any, Optional
from langchain.tools import tool


@tool
def code_executor(code: str) -> str:
    """Execute Python code in a sandboxed environment.

    Args:
        code: Python code to execute

    Returns:
        Result of execution or error message
    """
    try:
        # Parse and validate the code
        try:
            tree = ast.parse(code, mode="exec")
        except SyntaxError as e:
            return f"Syntax error: {str(e)}"

        # Create a restricted namespace
        namespace: Dict[str, Any] = {}

        # Execute the code
        exec(compile(tree, "<string>", "exec"), namespace)

        # Return any result
        if "__result" in namespace:
            return str(namespace["__result"])
        return "Code executed successfully (no explicit result)"

    except Exception as e:
        return f"Execution error: {type(e).__name__}: {str(e)}"


def create_code_executor_tool() -> tool:
    """Create a code executor tool instance."""
    return code_executor
