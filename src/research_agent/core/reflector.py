"""Reflector node - evaluates quality of results."""

from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

from src.research_agent.core.state import AgentState
from src.research_agent.config import Settings


def reflect_node(state: AgentState) -> AgentState:
    """Reflect on the last step's output and decide next action.

    Args:
        state: Current agent state

    Returns:
        Updated state with reflection
    """
    settings = Settings()
    plan = state["plan"]
    current_index = state["current_step_index"]
    intermediate_results = state["intermediate_results"]

    if not intermediate_results:
        state["reflection"] = "No results to reflect on"
        state["should_replan"] = False
        state["quality_score"] = 0.0
        return state

    # Get last result
    last_result = intermediate_results[-1]

    # Initialize LLM
    llm = ChatOllama(
        model=settings.llm_model,
        base_url=settings.llm_base_url,
        temperature=settings.llm_temperature,
    )

    # Create reflection prompt
    prompt = PromptTemplate.from_template(
        """You are a quality evaluator. Given a plan step and its output, evaluate:
1. Was the output helpful and relevant?
2. Does it meet the expected output criteria?

Plan step: {step}
Output: {output}

Provide:
- A quality score from 0.0 to 1.0
- A brief explanation
- Whether replanning is needed (quality < 0.5)

Respond as JSON with: quality_score (float), explanation (string), should_replan (boolean)."""
    )

    step = plan[current_index - 1] if current_index > 0 else {}
    output_text = last_result.get("output", "")

    chain = prompt | llm
    response = chain.invoke({"step": step, "output": output_text})

    # Parse response (simplified - in production, use proper JSON parsing)
    response_text = response.content if hasattr(response, "content") else str(response)

    # Update state
    state["reflection"] = response_text
    state["should_replan"] = False  # Default - can be parsed from response
    state["quality_score"] = 0.5  # Default - can be parsed from response
    state["status"] = "planning"

    return state
