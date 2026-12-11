"""Command-line interface for TaskFlow."""

import argparse
import logging
import os
import sys
from collections.abc import Sequence
from pathlib import Path

from taskflow.logging_config import configure_logging
from taskflow.service import TaskService
from taskflow.storage import StorageError


def build_parser() -> argparse.ArgumentParser:
    """Create the command parser. Keeping this separate makes it reusable."""
    parser = argparse.ArgumentParser(
        prog="taskflow",
        description="A tiny command-line task manager.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", nargs="+", help="Words describing the task")

    commands.add_parser("list", help="List all tasks")

    done_parser = commands.add_parser("done", help="Mark a task as completed")
    done_parser.add_argument("task_id", type=int, help="ID of the task")

    delete_parser = commands.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help="ID of the task")

    commands.add_parser("stats", help="Show task totals")
    return parser


def _data_directory() -> Path:
    """Use TASKFLOW_HOME when set; otherwise use ~/.taskflow."""
    configured_directory = os.getenv("TASKFLOW_HOME")
    if configured_directory:
        return Path(configured_directory).expanduser()
    return Path.home() / ".taskflow"


def main(argv: Sequence[str] | None = None) -> int:
    """Run one TaskFlow command and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    data_directory = _data_directory()
    logger = configure_logging(data_directory / "taskflow.log")
    service = TaskService(data_directory / "tasks.json")

    try:
        if args.command == "add":
            task = service.add_task(" ".join(args.title))
            print(f"Added task #{task.task_id}: {task.title}")
        elif args.command == "list":
            tasks = list(service.iter_tasks())
            if not tasks:
                print("No tasks yet. Add one with: taskflow add \"Your task\"")
            for task in tasks:
                marker = "x" if task.completed else " "
                print(f"[{marker}] #{task.task_id} {task.title}")
        elif args.command == "done":
            if service.complete_task(args.task_id):
                print(f"Marked task #{args.task_id} as completed.")
            else:
                print(f"Task #{args.task_id} was not found.")
                return 1
        elif args.command == "delete":
            if service.delete_task(args.task_id):
                print(f"Deleted task #{args.task_id}.")
            else:
                print(f"Task #{args.task_id} was not found.")
                return 1
        elif args.command == "stats":
            stats = service.get_stats()
            print(
                f"Total: {stats['total']} | Completed: {stats['completed']} "
                f"| Pending: {stats['pending']}"
            )
        return 0
    except (StorageError, OSError, ValueError) as exc:
        logger.exception("Command '%s' failed", args.command)
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
