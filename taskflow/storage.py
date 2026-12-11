"""JSON persistence for TaskFlow."""

import json
import logging
from pathlib import Path
from typing import Any

from taskflow.models import Task

logger = logging.getLogger("taskflow.storage")


class StorageError(Exception):
    """Raised when task data cannot be read or written safely."""


def load_tasks(path: Path) -> list[Task]:
    """Load tasks from JSON. A missing file represents an empty task list."""
    if not path.exists():
        logger.debug("No data file at %s; starting with an empty task list", path)
        return []

    try:
        raw_data: Any = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw_data, list):
            raise ValueError("The top level of the task file must be a JSON list.")
        tasks = [Task.from_dict(item) for item in raw_data]
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        raise StorageError(f"Could not read valid task data from '{path}': {exc}") from exc

    logger.debug("Loaded %d task(s) from %s", len(tasks), path)
    return tasks


def save_tasks(path: Path, tasks: list[Task]) -> None:
    """Save tasks as formatted JSON using a temporary file before replacing."""
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        serialized = [task.to_dict() for task in tasks]
        temporary_path.write_text(
            json.dumps(serialized, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        temporary_path.replace(path)
    except OSError as exc:
        raise StorageError(f"Could not save task data to '{path}': {exc}") from exc

    logger.debug("Saved %d task(s) to %s", len(tasks), path)
