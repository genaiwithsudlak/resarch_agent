"""Router - conditional logic for graph edges."""

from typing import Literal

from src.research_agent.core.state import AgentState


def route(state: AgentState) -> Literal["planner", "reflector", "complete"]:
    """Determine next node based on state.

    Args:
        state: Current agent state

    Returns:
        Next node name or "complete"
    """
    plan = state["plan"]
    current_index = state["current_step_index"]
    iteration_count = state.get("iteration_count", 0)
    max_iterations = state.get("max_iterations", 10)

    # Safety check - max iterations
    if iteration_count >= max_iterations:
        return "complete"

    # Check if all steps completed
    if current_index >= len(plan):
        return "complete"

    # Check if replanning needed
    if state.get("should_replan", False):
        return "planner"

    # Otherwise continue to reflector
    return "reflector"
