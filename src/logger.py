import logging
from pathlib import Path


def setup_logger():
    log_directory = Path("logs")
    log_directory.mkdir(exist_ok=True)

    logger = logging.getLogger("FIM")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.FileHandler(
            log_directory / "security.log"
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
def log_changes(changes):
    logger = setup_logger()

    if not changes:
        logger.info("Integrity check completed: No changes detected")
        return

    for change in changes:
        logger.warning(
            "File: %s | Status: %s",
            change["file"],
            change["status"]
        )
