# Python CLI To-Do List

A lightweight, persistent command-line To-Do list manager built with Python's standard library. Tasks are stored locally in JSON format with support for priorities, due dates, and status filtering.

## Features

- **Zero external dependencies** — runs on standard Python 3.10+
- **Persistent local storage** — automatically saves tasks to `tasks.json`
- **Priority sorting** — organize tasks by `high`, `medium`, or `low` priority
- **Due date validation** — attach `YYYY-MM-DD` deadlines to tasks
- **Full task lifecycle** — add, list, complete, delete, and clear finished tasks

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/python-todo-cli.git](https://github.com/YOUR_USERNAME/python-todo-cli.git)
   cd python-todo-cli
   ```

2. Run the app directly with Python:
   ```bash
   python todo.py --help
   ```

## Usage

### Add a task
```bash
python todo.py add "Push Python To-Do app to GitHub" -p high -d 2026-12-12
python todo.py add "Write unit tests with pytest" -p medium
```

### View tasks
```bash
# Show pending tasks
python todo.py list

# Show all tasks (including completed)
python todo.py list --all
```

Example output:
```text
ID   Status   Priority   Due Date     Task
------------------------------------------------------------
1    [ ]      High       2026-12-12   Push Python To-Do app to GitHub
2    [ ]      Medium     -            Write unit tests with pytest
```

### Complete, delete, or clear tasks
```bash
python todo.py done 1
python todo.py delete 2
python todo.py clear
```

## Future Enhancements

- Add `pytest` unit tests in a `tests/` directory
- Support task tags/categories (e.g., `--tag work`)
- Add colorized terminal output using `rich`