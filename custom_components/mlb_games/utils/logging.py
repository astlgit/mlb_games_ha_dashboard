"""Logging utilities for MLB Games."""
import logging

_LOGGER = logging.getLogger(__name__)


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance."""
    return logging.getLogger(f"mlb_games.{name}")
