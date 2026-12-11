from taskflow.cli import main


def test_cli_add_list_done_and_stats(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("TASKFLOW_HOME", str(tmp_path))

    assert main(["add", "Learn", "Python"]) == 0
    assert "Added task #1: Learn Python" in capsys.readouterr().out

    assert main(["list"]) == 0
    assert "[ ] #1 Learn Python" in capsys.readouterr().out

    assert main(["done", "1"]) == 0
    assert "completed" in capsys.readouterr().out

    assert main(["stats"]) == 0
    assert "Total: 1 | Completed: 1 | Pending: 0" in capsys.readouterr().out


def test_cli_delete_unknown_id_returns_nonzero(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("TASKFLOW_HOME", str(tmp_path))

    assert main(["delete", "404"]) == 1
    assert "was not found" in capsys.readouterr().out
