"""Ingest documents into the FAISS vector store."""

import argparse
import os
from pathlib import Path
from typing import List

from rich.console import Console

console = Console()


def ingest_documents(doc_dir: str, output_dir: str = "data/faiss_index") -> None:
    """Ingest documents from a directory into the FAISS index."""
    console.print(f"[bold]Ingesting documents from:[/bold] {doc_dir}")
    console.print(f"[bold]Output directory:[/bold] {output_dir}")

    # TODO: Implement document ingestion logic
    # This will be completed in Phase 4 when RAG is implemented
    console.print("[yellow]Document ingestion not yet implemented.[/yellow]")


def main():
    parser = argparse.ArgumentParser(description="Ingest documents into FAISS")
    parser.add_argument("--dir", required=True, help="Directory containing documents")
    parser.add_argument("--output", default="data/faiss_index", help="Output directory for FAISS index")
    args = parser.parse_args()

    if not os.path.exists(args.dir):
        console.print(f"[red]Error:[/red] Directory '{args.dir}' does not exist")
        return

    os.makedirs(args.output, exist_ok=True)
    ingest_documents(args.dir, args.output)


if __name__ == "__main__":
    main()
