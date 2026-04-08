"""State schema for the research agent."""

from typing import TypedDict, Literal, Any


class AgentState(TypedDict, total=False):
    """State schema for the research agent.

    Attributes:
        user_query: The original user query
        plan: List of planned steps
        current_step_index: Index of current step being executed
        intermediate_results: Results from executed steps
        tool_calls: Log of all tool invocations
        reflection: LLM evaluation of last step
        should_replan: Whether to go back to planner
        quality_score: Quality rating (0.0-1.0)
        messages: Conversation history
        context_chunks: Retrieved RAG chunks
        iteration_count: Current iteration count
        max_iterations: Maximum allowed iterations
        status: Current agent status
        final_output: Formatted final answer
    """

    # Input
    user_query: str

    # Planning
    plan: list[dict]
    current_step_index: int

    # Execution
    intermediate_results: list[dict]
    tool_calls: list[dict]

    # Reflection
    reflection: str
    should_replan: bool
    quality_score: float

    # Memory
    messages: list
    context_chunks: list[str]

    # Control
    iteration_count: int
    max_iterations: int
    status: Literal["planning", "executing", "reflecting", "complete", "error"]

    # Output
    final_output: str
