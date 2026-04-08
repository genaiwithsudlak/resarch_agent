"""Planner node - generates step-by-step plans."""

import json
from typing import List, Dict, Any

from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import JsonOutputParser

from src.research_agent.core.state import AgentState
from src.research_agent.config import Settings


def plan_node(state: AgentState) -> AgentState:
    """Generate a plan for the research task.

    Args:
        state: Current agent state

    Returns:
        Updated state with plan
    """
    settings = Settings()
    query = state["user_query"]

    # Initialize LLM
    llm = ChatOllama(
        model=settings.llm_model,
        base_url=settings.llm_base_url,
        temperature=settings.llm_temperature,
    )

    # Plan schema for structured output
    plan_schema = {
        "type": "object",
        "properties": {
            "steps": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "step_id": {"type": "integer"},
                        "description": {"type": "string"},
                        "tool_hint": {"type": "string"},
                        "expected_output": {"type": "string"},
                    },
                    "required": ["step_id", "description", "tool_hint", "expected_output"],
                },
            }
        },
        "required": ["steps"],
    }

    # Create prompt template
    prompt = PromptTemplate.from_template(
        """You are a research assistant. Given a query, create a step-by-step plan to gather information.

Current query: {query}

Available tools:
- web_search: Search the web for current information
- pdf_reader: Extract text from PDF files
- file_manager: Read/write files for notes and reports
- code_executor: Execute Python code safely
- vector_search: Semantic search over indexed documents

Create a plan that uses these tools effectively. Return JSON with a 'steps' array.
Each step should have: step_id, description, tool_hint, expected_output

Format response as valid JSON only."""
    )

    # Get plan from LLM
    chain = prompt | llm | JsonOutputParser()
    result = chain.invoke({"query": query})

    # Update state
    state["plan"] = result["steps"]
    state["current_step_index"] = 0
    state["status"] = "executing"

    return state
