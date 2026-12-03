# Study Planner

A lightweight command-line study planner for keeping track of coursework, revision, and assignment deadlines. Tasks are stored in a local JSON file, so no account, database, or third-party package is required.

## Features

- Add study tasks, with an optional due date.
- List tasks and see which ones are complete.
- Mark a task complete or delete it by its short ID.
- Keep task data between runs in a local JSON file.
- Use a custom data-file path for separate plans or testing.
- Validate task titles and ISO-format due dates.

## Technologies

- Python 3.9+
- Python standard library: `argparse`, `json`, `datetime`, `pathlib`, `unittest`

## Getting started

1. Install Python 3.9 or newer.
2. Clone or download this repository.
3. Open a terminal in the project directory.
4. Run a command:

```bash
python study_planner.py add "Review lecture notes" --due 2026-12-10
python study_planner.py list
```

The default task file is `~/.study-planner.json` (in your user home directory). To use another file, pass `--data-file` before the command:

```bash
python study_planner.py --data-file ./my-tasks.json add "Prepare lab report"
python study_planner.py --data-file ./my-tasks.json list
```

## Commands

```text
python study_planner.py add "Task title" [--due YYYY-MM-DD]
python study_planner.py list
python study_planner.py complete TASK_ID
python study_planner.py delete TASK_ID
```

The `complete` and `delete` commands use the ID shown by `list` or printed when adding a task.

## Run the tests

From the project directory:

```bash
python -m unittest discover -s tests -v
```

## Example

```text
$ python study_planner.py add "Read chapter 4" --due 2026-12-10
Added [a1b2c3d4] Read chapter 4 (due 2026-12-10)
$ python study_planner.py list
[ ] a1b2c3d4  Read chapter 4 | due 2026-12-10
```

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
