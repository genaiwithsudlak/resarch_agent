"""Structured logging configuration."""

import structlog
from structlog.types import BindableLogger

from src.research_agent.config.settings import Settings

# Configure structlog
structlog.configure(
    processors=[
        structlog.contextvars.merge_contextvars,
        structlog.processors.add_log_level,
        structlog.processors.format_exc_info,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.dev.ConsoleRenderer(event_key="msg"),
    ],
    context_class=dict,
    logger_factory=structlog.PrintLoggerFactory(),
    cache_logger_on_first_use=False,
)


def get_logger(name: str = "research_agent") -> BindableLogger:
    """Get a structured logger instance."""
    return structlog.get_logger(name)


# Create default logger instance
logger = get_logger()
