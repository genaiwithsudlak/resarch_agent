"""LangGraph state machine for the research agent."""

from typing import Literal, Any, List
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from src.research_agent.core.state import AgentState


def create_agent_graph() -> StateGraph:
    """Create the research agent graph.

    Returns:
        Configured StateGraph
    """
    # Import node functions
    from .planner import plan_node
    from .executor import execute_node
    from .reflector import reflect_node
    from .router import route

    # Build the graph
    builder = StateGraph(AgentState)

    # Add nodes
    builder.add_node("planner", plan_node)
    builder.add_node("executor", execute_node)
    builder.add_node("reflector", reflect_node)
    builder.add_node("output", lambda state: state)  # Final output node

    # Add edges
    builder.add_edge("planner", "executor")
    builder.add_edge("reflector", "output")

    # Conditional edges from executor
    builder.add_conditional_edges(
        "executor",
        route,
        {
            "planner": "planner",
            "reflector": "reflector",
            "complete": END,
        },
    )

    # Conditional edges from reflector
    builder.add_conditional_edges(
        "reflector",
        lambda x: "complete" if x.get("status") == "complete" else "output",
        {"complete": END, "output": "output"},
    )

    # Set entry point
    builder.set_entry_point("planner")

    # Add checkpointing
    checkpointer = MemorySaver()

    return builder.compile(checkpointer=checkpointer)
