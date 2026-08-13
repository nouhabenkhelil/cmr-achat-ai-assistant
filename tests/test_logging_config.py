import logging
from pathlib import Path

from app.core.logging_config import configure_logging


def test_configure_logging_creates_log_directory_and_file(tmp_path: Path) -> None:
    log_file_path = tmp_path / "logs" / "app.log"

    configure_logging(level="INFO", log_file_path=log_file_path)
    logging.getLogger("tests.logging").info("logging_config_test")

    assert log_file_path.parent.exists()
    assert log_file_path.exists()


def test_configure_logging_keeps_application_startable() -> None:
    configure_logging(level="INFO", log_file_path=Path("logs/app.log"))

    assert logging.getLogger().level == logging.INFO
