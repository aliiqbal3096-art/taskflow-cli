# TaskFlow CLI

A beginner-friendly command-line task manager built to practise Week 1 Python skills: data types, collections, functions, loops, comprehensions, classes, generators, type hints, exceptions, JSON, modules, virtual environments, pytest, logging and debugging.

## Features

- Add tasks with multi-word titles.
- List tasks and see their completion status.
- Mark tasks complete or delete them.
- Display task statistics.
- Persist tasks in a JSON file.
- Record application events in a rotating log file.
- Run automated tests with pytest.

## Requirements

- Python 3.11 or newer
- pip

## 1. Create and activate a virtual environment

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

If PowerShell blocks activation, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## 2. Run the application

```bash
python -m taskflow add "Revise Python functions"
python -m taskflow add "Practise pytest"
python -m taskflow list
python -m taskflow done 1
python -m taskflow stats
python -m taskflow delete 2
```

You can also use the installed command `taskflow` after the editable install.

By default, TaskFlow stores data and logs in `~/.taskflow/`. To use a different folder, set `TASKFLOW_HOME`.

PowerShell example:

```powershell
$env:TASKFLOW_HOME = "$PWD\.taskflow-data"
```

## 3. Run the tests

```bash
python -m pytest
```

The tests use pytest's `tmp_path` fixture, so they create temporary data instead of changing your real task file.

## 4. Practise logging and debugging

Normal application events are written to `taskflow.log` inside the TaskFlow data directory. To see debug messages in the terminal, enable debug mode.

PowerShell:

```powershell
$env:TASKFLOW_DEBUG = "1"
python -m taskflow list
```

Linux / macOS:

```bash
TASKFLOW_DEBUG=1 python -m taskflow list
```

For a guided debugging session, place `breakpoint()` inside `TaskService.add_task`, then run:

```bash
python -m pdb -m taskflow add "Debug this task"
```

Useful `pdb` commands: `n` (next line), `s` (step into), `p variable_name` (print a value), `c` (continue), and `q` (quit).

## 5. Suggested learning challenges

1. Add an `edit` command that changes a task title.
2. Add a `pending` command that lists only unfinished tasks.
3. Add a `priority` field with values `low`, `medium`, and `high`.
4. Write tests for every new behavior before considering it finished.
5. Deliberately introduce a small bug, reproduce it with a test, use a breakpoint or logs to find it, then fix it.

## 6. Push to GitHub

Create an empty repository on GitHub named `taskflow-cli` (do not initialize it with a README, license or `.gitignore`, because this project already contains those files). Then run these commands from this project folder:

```bash
git init -b main
git add .
git commit -m "Build TaskFlow CLI with tests and logging"
git remote add origin https://github.com/YOUR-USERNAME/taskflow-cli.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Never put passwords or access tokens into the remote URL or source files.

## Project structure

```text
taskflow-cli/
├── taskflow/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── logging_config.py
│   ├── models.py
│   ├── service.py
│   └── storage.py
├── tests/
│   ├── test_cli.py
│   ├── test_service.py
│   └── test_storage.py
├── .gitignore
├── pyproject.toml
└── README.md
```
