"""Logging configuration for TaskFlow."""

import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path


def configure_logging(log_file: Path) -> logging.Logger:
    """Configure the application logger and return it."""
    debug_enabled = os.getenv("TASKFLOW_DEBUG", "").lower() in {"1", "true", "yes"}
    level = logging.DEBUG if debug_enabled else logging.INFO

    logger = logging.getLogger("taskflow")
    logger.setLevel(level)
    logger.propagate = False

    # Replace old handlers so repeated CLI calls do not duplicate log lines.
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    log_file.parent.mkdir(parents=True, exist_ok=True)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = RotatingFileHandler(
        log_file, maxBytes=500_000, backupCount=2, encoding="utf-8"
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setLevel(logging.DEBUG if debug_enabled else logging.ERROR)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger
