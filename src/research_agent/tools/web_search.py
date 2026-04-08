"""Web search tool using Tavily API."""

from typing import Optional
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.tools import tool

from src.research_agent.config import Settings


@tool
def web_search(query: str) -> str:
    """Search the web for current information and latest news.

    Args:
        query: The search query to execute

    Returns:
        Search results as a formatted string
    """
    settings = Settings()

    if not settings.tavily_api_key:
        raise ValueError("TAVILY_API_KEY not configured")

    search_tool = TavilySearchResults(
        api_key=settings.tavily_api_key,
        max_results=5,
        name="web_search",
        description="Search the web for current information and latest news",
    )

    return search_tool.run(query)


def create_web_search_tool(settings: Optional[Settings] = None) -> tool:
    """Create a web search tool configured with API key."""
    return web_search
