"""Output formatting for research results."""

from typing import List, Dict, Any
from datetime import datetime


class OutputFormatter:
    """Format research results as structured output."""

    @staticmethod
    def format_markdown(
        query: str,
        results: List[Dict[str, Any]],
        sources: List[Dict[str, str]] = None,
    ) -> str:
        """Format results as Markdown.

        Args:
            query: Original query
            results: List of intermediate results
            sources: List of source citations

        Returns:
            Formatted Markdown string
        """
        lines = [
            f"# Research Results",
            f"",
            f"**Query:** {query}",
            f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"",
        ]

        for i, result in enumerate(results, 1):
            lines.append(f"## Step {i}")
            lines.append("")
            if "output" in result:
                lines.append(result["output"])
            if "status" in result:
                lines.append(f"**Status:** {result['status']}")
            lines.append("")

        if sources:
            lines.append("## Sources")
            lines.append("")
            for source in sources:
                if "title" in source and "url" in source:
                    lines.append(f"- [{source['title']}]({source['url']})")
                elif "text" in source:
                    lines.append(f"- {source['text']}")
            lines.append("")

        return "\n".join(lines)

    @staticmethod
    def format_bullet_points(results: List[Dict[str, Any]]) -> str:
        """Format results as bullet points.

        Args:
            results: List of intermediate results

        Returns:
            Formatted bullet points string
        """
        lines = []
        for i, result in enumerate(results, 1):
            lines.append(f"- Step {i}: {result.get('description', 'N/A')}")
            if "output" in result:
                output = result["output"][:200] + "..." if len(result["output"]) > 200 else result["output"]
                lines.append(f"  - Result: {output}")
        return "\n".join(lines)
