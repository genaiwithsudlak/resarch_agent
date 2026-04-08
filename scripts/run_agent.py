#!/usr/bin/env python
"""CLI entry point for the research agent."""

import typer
from rich.console import Console
from rich.panel import Panel

from src.research_agent.config.settings import Settings

app = typer.Typer(help="Dynamic Research Agent CLI")
console = Console()


def version_callback(value: bool) -> None:
    """Print the version and exit."""
    if value:
        console.print(Panel.fit("[bold cyan]Research Agent v0.1.0", border_style="cyan"))
        raise typer.Exit()


@app.callback()
def main(
    ctx: typer.Context,
    version: bool = typer.Option(False, "--version", callback=version_callback, help="Show version"),
):
    """Research Agent - An autonomous AI research agent."""
    ctx.obj = Settings()


if __name__ == "__main__":
    app()
