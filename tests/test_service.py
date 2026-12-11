import pytest

from taskflow.service import TaskService


def test_add_task_trims_title_and_increments_id(tmp_path):
    service = TaskService(tmp_path / "tasks.json")

    first = service.add_task("  Learn Python  ")
    second = service.add_task("Write tests")

    assert (first.task_id, first.title) == (1, "Learn Python")
    assert second.task_id == 2


def test_add_task_rejects_blank_title(tmp_path):
    service = TaskService(tmp_path / "tasks.json")

    with pytest.raises(ValueError, match="cannot be empty"):
        service.add_task("   ")


def test_complete_task_changes_state(tmp_path):
    service = TaskService(tmp_path / "tasks.json")
    task = service.add_task("Practice pytest")

    assert service.complete_task(task.task_id) is True
    assert list(service.iter_tasks())[0].completed is True


def test_complete_missing_task_returns_false(tmp_path):
    service = TaskService(tmp_path / "tasks.json")
    assert service.complete_task(999) is False


def test_delete_task_and_stats(tmp_path):
    service = TaskService(tmp_path / "tasks.json")
    first = service.add_task("Task one")
    second = service.add_task("Task two")
    service.complete_task(first.task_id)

    assert service.get_stats() == {"total": 2, "completed": 1, "pending": 1}
    assert service.delete_task(second.task_id) is True
    assert service.get_stats() == {"total": 1, "completed": 1, "pending": 0}
