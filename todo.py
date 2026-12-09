#!/usr/bin/env python3

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).parent / "tasks.json"
PRIORITY_ORDER = {"high": 1, "medium": 2, "low": 3}


def load_tasks() -> list[dict[str, Any]]:
    """Load tasks from the local JSON file."""
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[dict[str, Any]]) -> None:
    """Persist tasks to the local JSON file."""
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(title: str, priority: str = "medium", due: str | None = None) -> None:
    """Create and save a new task."""
    if due:
        try:
            datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            print("Error: Due date must use YYYY-MM-DD format (e.g., 2026-12-15).")
            return

    tasks = load_tasks()
    next_id = max((task["id"] for task in tasks), default=0) + 1

    new_task = {
        "id": next_id,
        "title": title.strip(),
        "priority": priority,
        "due": due or "-",
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Added task #{next_id}: '{new_task['title']}' [{priority}]")


def list_tasks(show_all: bool = False) -> None:
    """Display tasks sorted by completion status and priority."""
    tasks = load_tasks()
    if not show_all:
        tasks = [t for t in tasks if not t["completed"]]

    if not tasks:
        print("No tasks to display. Add one with: python todo.py add \"Your task\"")
        return

    tasks.sort(key=lambda t: (t["completed"], PRIORITY_ORDER.get(t["priority"], 2), t["id"]))

    print(f"\n{'ID':<4} {'Status':<8} {'Priority':<10} {'Due Date':<12} {'Task'}")
    print("-" * 60)
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(
            f"{task['id']:<4} {status:<8} {task['priority'].capitalize():<10} "
            f"{task['due']:<12} {task['title']}"
        )
    print()


def complete_task(task_id: int) -> None:
    """Mark a task as completed by its ID."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print(f"Task #{task_id} is already completed.")
                return
            task["completed"] = True
            save_tasks(tasks)
            print(f"Completed task #{task_id}: '{task['title']}'")
            return
    print(f"Error: Task #{task_id} not found.")


def delete_task(task_id: int) -> None:
    """Delete a task permanently by its ID."""
    tasks = load_tasks()
    updated_tasks = [t for t in tasks if t["id"] != task_id]
    if len(updated_tasks) == len(tasks):
        print(f"Error: Task #{task_id} not found.")
        return
    save_tasks(updated_tasks)
    print(f"Deleted task #{task_id}.")


def clear_completed() -> None:
    """Remove all completed tasks."""
    tasks = load_tasks()
    remaining = [t for t in tasks if not t["completed"]]
    removed_count = len(tasks) - len(remaining)
    save_tasks(remaining)
    print(f"Cleared {removed_count} completed task(s).")


def build_parser() -> argparse.ArgumentParser:
    """Configure CLI subcommands and arguments."""
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A simple command-line To-Do list manager.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", type=str, help="Description of the task")
    add_parser.add_argument(
        "-p",
        "--priority",
        choices=["low", "medium", "high"],
        default="medium",
        help="Task priority level (default: medium)",
    )
    add_parser.add_argument(
        "-d",
        "--due",
        type=str,
        default=None,
        help="Optional due date in YYYY-MM-DD format",
    )

    # list
    list_parser = subparsers.add_parser("list", help="List pending tasks")
    list_parser.add_argument(
        "-a",
        "--all",
        action="store_true",
        help="Include completed tasks",
    )

    # done
    done_parser = subparsers.add_parser("done", help="Mark a task as completed")
    done_parser.add_argument("id", type=int, help="ID of the task to complete")

    # delete
    del_parser = subparsers.add_parser("delete", help="Delete a task by ID")
    del_parser.add_argument("id", type=int, help="ID of the task to delete")

    # clear
    subparsers.add_parser("clear", help="Remove all completed tasks")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title, priority=args.priority, due=args.due)
    elif args.command == "list":
        list_tasks(show_all=args.all)
    elif args.command == "done":
        complete_task(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    elif args.command == "clear":
        clear_completed()


if __name__ == "__main__":
    main()