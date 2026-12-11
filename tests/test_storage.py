import json

import pytest

from taskflow.models import Task
from taskflow.storage import StorageError, load_tasks, save_tasks


def test_missing_file_returns_empty_list(tmp_path):
    assert load_tasks(tmp_path / "missing.json") == []


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "data" / "tasks.json"
    original = [Task(task_id=1, title="Revise Python")]

    save_tasks(path, original)

    loaded = load_tasks(path)
    assert len(loaded) == 1
    assert loaded[0].task_id == 1
    assert loaded[0].title == "Revise Python"
    assert loaded[0].completed is False


def test_invalid_json_raises_storage_error(tmp_path):
    path = tmp_path / "tasks.json"
    path.write_text("{not valid JSON", encoding="utf-8")

    with pytest.raises(StorageError):
        load_tasks(path)


def test_json_with_wrong_top_level_type_raises_storage_error(tmp_path):
    path = tmp_path / "tasks.json"
    path.write_text(json.dumps({"task_id": 1}), encoding="utf-8")

    with pytest.raises(StorageError):
        load_tasks(path)
