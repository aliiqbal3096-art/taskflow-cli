"""Data models used by TaskFlow."""

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Task:
    """One task stored by the application."""

    task_id: int
    title: str
    completed: bool = False
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    def __post_init__(self) -> None:
        if self.task_id < 1:
            raise ValueError("Task ID must be a positive integer.")
        self.title = self.title.strip()
        if not self.title:
            raise ValueError("Task title cannot be empty.")
        if not isinstance(self.completed, bool):
            raise ValueError("Task completion state must be True or False.")

    def to_dict(self) -> dict[str, Any]:
        """Convert this task into JSON-compatible data."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Task":
        """Build a Task from a dictionary loaded from JSON."""
        if not isinstance(data, dict):
            raise ValueError("Each saved task must be a JSON object.")
        completed = data.get("completed", False)
        if not isinstance(completed, bool):
            raise ValueError("Task completion state must be True or False.")
        return cls(
            task_id=int(data["task_id"]),
            title=str(data["title"]),
            completed=completed,
            created_at=str(data.get("created_at", "")),
        )
