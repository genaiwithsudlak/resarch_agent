"""PDF reader tool for document ingestion."""

import fitz  # PyMuPDF
from pathlib import Path
from typing import Optional
from langchain.tools import tool


@tool
def pdf_reader(file_path: str) -> str:
    """Read text content from PDF files.

    Args:
        file_path: Path to the PDF file

    Returns:
        Extracted text from the PDF
    """
    path = Path(file_path)
    if not path.exists():
        return f"Error: File '{file_path}' not found"

    try:
        doc = fitz.open(path)
        text_parts = []

        for page in doc:
            text_parts.append(f"--- Page {page.number + 1} ---")
            text_parts.append(page.get_text())

        doc.close()
        return "\n".join(text_parts)

    except Exception as e:
        return f"Error reading PDF: {str(e)}"


def create_pdf_reader_tool() -> tool:
    """Create a PDF reader tool instance."""
    return pdf_reader
