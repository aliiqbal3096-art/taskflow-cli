"""Application rules for creating and managing tasks."""

import logging
from collections.abc import Iterator
from pathlib import Path

from taskflow.models import Task
from taskflow.storage import load_tasks, save_tasks

logger = logging.getLogger("taskflow.service")


class TaskService:
    """Coordinates task operations and JSON storage."""

    def __init__(self, data_file: Path) -> None:
        self.data_file = data_file

    def iter_tasks(self) -> Iterator[Task]:
        """Yield tasks in ID order (a simple generator)."""
        tasks = sorted(load_tasks(self.data_file), key=lambda task: task.task_id)
        yield from tasks

    def add_task(self, title: str) -> Task:
        """Create and save a task after validating its title."""
        cleaned_title = title.strip()
        if not cleaned_title:
            raise ValueError("Task title cannot be empty.")

        tasks = load_tasks(self.data_file)
        next_id = max((task.task_id for task in tasks), default=0) + 1
        task = Task(task_id=next_id, title=cleaned_title)
        tasks.append(task)
        save_tasks(self.data_file, tasks)
        logger.info("Created task #%d", task.task_id)
        return task

    def complete_task(self, task_id: int) -> bool:
        """Mark a task complete. Return False when its ID does not exist."""
        tasks = load_tasks(self.data_file)
        for task in tasks:
            if task.task_id == task_id:
                task.completed = True
                save_tasks(self.data_file, tasks)
                logger.info("Completed task #%d", task_id)
                return True
        logger.warning("Could not complete task #%d: ID not found", task_id)
        return False

    def delete_task(self, task_id: int) -> bool:
        """Delete a task. Return False when its ID does not exist."""
        tasks = load_tasks(self.data_file)
        remaining_tasks = [task for task in tasks if task.task_id != task_id]
        if len(remaining_tasks) == len(tasks):
            logger.warning("Could not delete task #%d: ID not found", task_id)
            return False
        save_tasks(self.data_file, remaining_tasks)
        logger.info("Deleted task #%d", task_id)
        return True

    def get_stats(self) -> dict[str, int]:
        """Return total, completed and pending task counts."""
        tasks = list(self.iter_tasks())
        completed = sum(task.completed for task in tasks)
        return {
            "total": len(tasks),
            "completed": completed,
            "pending": len(tasks) - completed,
        }
