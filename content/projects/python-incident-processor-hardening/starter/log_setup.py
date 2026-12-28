"""Write the log as JSON, one object per line. You don't need to change this file."""

import json
import logging
from pathlib import Path

STANDARD_FIELDS = set(vars(logging.makeLogRecord({}))) | {"message", "asctime"}


class JsonFormatter(logging.Formatter):
    """Turn each log record into a line of JSON, with its extra fields."""

    def format(self, record: logging.LogRecord) -> str:
        """Return the record as JSON."""
        line = {
            "time": self.formatTime(record, "%Y-%m-%dT%H:%M:%S"),
            "level": record.levelname,
            "message": record.getMessage(),
        }
        for name, value in vars(record).items():
            if name not in STANDARD_FIELDS:
                line[name] = value
        return json.dumps(line, ensure_ascii=False)


def setup_logging(path: Path) -> logging.Logger:
    """Return a logger that writes to `path`. Each run starts a new file."""
    path.parent.mkdir(exist_ok=True)
    handler = logging.FileHandler(path, mode="w", encoding="utf-8")
    handler.setFormatter(JsonFormatter())
    logger = logging.getLogger("processor")
    logger.handlers.clear()
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    return logger
