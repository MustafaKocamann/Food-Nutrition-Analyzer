"""Logging configuration for Food Nutrition Analyzer."""

import logging
import sys


def setup_logging(level_name: str) -> logging.Logger:
    """Configures and returns a consistent logger instance for the application.

    Ensures that handlers are not duplicated upon repeated calls.

    Args:
        level_name: String representing log level (e.g., 'DEBUG', 'INFO', 'WARNING').

    Returns:
        logging.Logger: Fully configured logger instance.
    """
    logger = logging.getLogger("food_nutrition_analyzer")

    # Clear existing handlers to prevent duplicate logs
    if logger.handlers:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)

    # Resolve log level dynamically
    log_level = getattr(logging, level_name.upper(), logging.INFO)
    logger.setLevel(log_level)

    # Establish consistent formatter
    formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Create stream handler writing to stdout
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    console_handler.setLevel(log_level)

    logger.addHandler(console_handler)

    # Disable propagation to root logger to prevent duplicated messages by default root handlers
    logger.propagate = False

    return logger
