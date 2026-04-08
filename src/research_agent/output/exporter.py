"""Export research results to files."""

from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime

from fpdf import FPDF
from src.research_agent.output.formatter import OutputFormatter


class ResultExporter:
    """Export research results to various formats."""

    @staticmethod
    def export_markdown(
        query: str,
        results: List[Dict[str, Any]],
        output_path: str,
        sources: List[Dict[str, str]] = None,
    ) -> str:
        """Export results to Markdown file.

        Args:
            query: Original query
            results: List of intermediate results
            output_path: Path to save file
            sources: List of source citations

        Returns:
            Path to saved file
        """
        formatter = OutputFormatter()
        content = formatter.format_markdown(query, results, sources)

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)

        return str(path)

    @staticmethod
    def export_pdf(
        query: str,
        results: List[Dict[str, Any]],
        output_path: str,
        sources: List[Dict[str, str]] = None,
    ) -> str:
        """Export results to PDF file.

        Args:
            query: Original query
            results: List of intermediate results
            output_path: Path to save file
            sources: List of source citations

        Returns:
            Path to saved file
        """
        formatter = OutputFormatter()
        content = formatter.format_markdown(query, results, sources)

        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_font("Arial", size=12)

        # Title
        pdf.set_font("Arial", "B", size=16)
        pdf.cell(0, 10, "Research Results", ln=True)
        pdf.ln(5)

        # Query
        pdf.set_font("Arial", "I", size=10)
        pdf.cell(0, 10, f"Query: {query}", ln=True)
        pdf.ln(5)

        # Results
        pdf.set_font("Arial", size=12)
        for i, result in enumerate(results, 1):
            pdf.set_font("Arial", "B", size=12)
            pdf.cell(0, 10, f"Step {i}", ln=True)
            pdf.set_font("Arial", size=10)
            if "output" in result:
                # Split into multiple cells if needed
                output = result["output"][:500]  # Limit for PDF
                pdf.multi_cell(0, 6, output)
            pdf.ln(5)

        # Sources
        if sources:
            pdf.set_font("Arial", "B", size=12)
            pdf.cell(0, 10, "Sources", ln=True)
            pdf.set_font("Arial", size=10)
            for source in sources:
                if "title" in source and "url" in source:
                    pdf.cell(0, 6, f"- {source['title']}: {source['url']}", ln=True)

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        pdf.output(str(path))

        return str(path)
