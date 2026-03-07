import logging
import sys

from app.core.config import settings


def setup_logging() -> None:
    """
    Configure application-wide logging.
    """

    log_level = settings.LOG_LEVEL.upper()

    logging.basicConfig(
        level=log_level,
        format=(
            "%(asctime)s | %(levelname)s | %(name)s | "
            "%(filename)s:%(lineno)d | %(message)s"
        ),
        handlers=[logging.StreamHandler(sys.stdout)],
    )


def get_logger(name: str) -> logging.Logger:
    """
    Return a logger instance for a specific module.
    """
    return logging.getLogger(name)