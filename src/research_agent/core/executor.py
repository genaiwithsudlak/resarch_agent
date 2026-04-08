"""Executor node - executes plan steps."""

from typing import List, Dict, Any

from src.research_agent.core.state import AgentState
from src.research_agent.tools import (
    web_search,
    pdf_reader,
    file_manager,
    code_executor,
    vector_search,
)
from src.research_agent.config import Settings


def execute_node(state: AgentState) -> AgentState:
    """Execute the current plan step.

    Args:
        state: Current agent state

    Returns:
        Updated state with result
    """
    plan = state["plan"]
    current_index = state["current_step_index"]

    if current_index >= len(plan):
        state["status"] = "complete"
        return state

    step = plan[current_index]
    tool_hint = step.get("tool_hint", "web_search")

    # Map tool hints to actual tools
    tool_map = {
        "web_search": web_search,
        "pdf_reader": pdf_reader,
        "file_manager": file_manager,
        "code_executor": code_executor,
        "vector_search": vector_search,
    }

    tool = tool_map.get(tool_hint)
    if not tool:
        state["intermediate_results"].append({
            "step_id": step.get("step_id"),
            "description": step.get("description"),
            "output": f"Error: Unknown tool '{tool_hint}'",
            "status": "failed",
        })
        state["status"] = "reflecting"
        return state

    try:
        # Execute the tool
        result = tool.run(step.get("description", ""))

        # Update state
        state["intermediate_results"].append({
            "step_id": step.get("step_id"),
            "description": step.get("description"),
            "output": result,
            "status": "success",
        })
        state["tool_calls"].append({
            "tool": tool_hint,
            "input": step.get("description"),
            "output": result,
        })

        # Move to next step
        state["current_step_index"] += 1
        state["status"] = "reflecting"

    except Exception as e:
        state["intermediate_results"].append({
            "step_id": step.get("step_id"),
            "description": step.get("description"),
            "output": f"Error: {str(e)}",
            "status": "failed",
        })
        state["tool_calls"].append({
            "tool": tool_hint,
            "input": step.get("description"),
            "error": str(e),
        })
        state["status"] = "reflecting"

    return state
