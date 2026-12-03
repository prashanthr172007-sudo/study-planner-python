"""A small command-line study planner backed by a local JSON file."""

import argparse
import json
import sys
import uuid
from datetime import date
from pathlib import Path


DEFAULT_DATA_FILE = Path.home() / ".study-planner.json"


def load_tasks(data_file):
    """Load tasks, returning an empty list when the data file does not exist."""
    try:
        with data_file.open(encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError(f"Could not parse task data in {data_file}: {error}") from error

    if not isinstance(tasks, list) or any(not isinstance(task, dict) for task in tasks):
        raise ValueError(f"Task data in {data_file} must be a JSON list of objects.")
    return tasks


def save_tasks(data_file, tasks):
    """Write tasks to disk, creating the parent directory when needed."""
    data_file.parent.mkdir(parents=True, exist_ok=True)
    with data_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)
        file.write("\n")


def add_task(tasks, title, due_date=None):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    if due_date:
        date.fromisoformat(due_date)

    task = {
        "id": uuid.uuid4().hex[:8],
        "title": title,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    return task


def complete_task(tasks, task_id):
    for task in tasks:
        if task.get("id") == task_id:
            task["completed"] = True
            return task
    raise ValueError(f"No task found with ID {task_id}.")


def delete_task(tasks, task_id):
    for index, task in enumerate(tasks):
        if task.get("id") == task_id:
            return tasks.pop(index)
    raise ValueError(f"No task found with ID {task_id}.")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Organize study tasks and due dates from your terminal."
    )
    parser.add_argument(
        "--data-file",
        type=Path,
        default=DEFAULT_DATA_FILE,
        help=f"task storage file (default: {DEFAULT_DATA_FILE})",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="add a study task")
    add_parser.add_argument("title", help="short description of the task")
    add_parser.add_argument("--due", help="optional due date in YYYY-MM-DD format")

    commands.add_parser("list", help="show all study tasks")

    complete_parser = commands.add_parser("complete", help="mark a task as complete")
    complete_parser.add_argument("task_id", help="ID shown by the list command")

    delete_parser = commands.add_parser("delete", help="remove a task")
    delete_parser.add_argument("task_id", help="ID shown by the list command")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        tasks = load_tasks(args.data_file)
        if args.command == "add":
            task = add_task(tasks, args.title, args.due)
            save_tasks(args.data_file, tasks)
            due = f" (due {task['due_date']})" if task["due_date"] else ""
            print(f"Added [{task['id']}] {task['title']}{due}")
        elif args.command == "list":
            if not tasks:
                print("No study tasks yet. Add one with: study_planner.py add \"Read chapter 1\"")
                return 0
            for task in tasks:
                status = "x" if task.get("completed") else " "
                due = f" | due {task['due_date']}" if task.get("due_date") else ""
                print(f"[{status}] {task['id']}  {task['title']}{due}")
        elif args.command == "complete":
            task = complete_task(tasks, args.task_id)
            save_tasks(args.data_file, tasks)
            print(f"Completed [{task['id']}] {task['title']}")
        elif args.command == "delete":
            task = delete_task(tasks, args.task_id)
            save_tasks(args.data_file, tasks)
            print(f"Deleted [{task['id']}] {task['title']}")
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
