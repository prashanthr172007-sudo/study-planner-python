import json
import tempfile
import unittest
from pathlib import Path

from study_planner import (
    add_task,
    complete_task,
    delete_task,
    load_tasks,
    main,
    save_tasks,
)


class StudyPlannerTests(unittest.TestCase):
    def test_add_task_trims_title_and_stores_due_date(self):
        tasks = []

        task = add_task(tasks, "  Review lecture notes  ", "2026-12-10")

        self.assertEqual(task["title"], "Review lecture notes")
        self.assertEqual(task["due_date"], "2026-12-10")
        self.assertFalse(task["completed"])
        self.assertEqual(len(task["id"]), 8)

    def test_add_task_rejects_empty_title_and_invalid_date(self):
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            add_task([], "   ")
        with self.assertRaises(ValueError):
            add_task([], "Study", "not-a-date")

    def test_complete_and_delete_task(self):
        tasks = [add_task([], "Prepare for exam")]
        task_id = tasks[0]["id"]

        self.assertTrue(complete_task(tasks, task_id)["completed"])
        self.assertEqual(delete_task(tasks, task_id)["id"], task_id)
        self.assertEqual(tasks, [])

    def test_load_and_save_tasks(self):
        with tempfile.TemporaryDirectory() as directory:
            data_file = Path(directory) / "nested" / "tasks.json"
            tasks = [add_task([], "Read chapter 2")]

            save_tasks(data_file, tasks)

            self.assertEqual(load_tasks(data_file), tasks)
            self.assertEqual(json.loads(data_file.read_text(encoding="utf-8")), tasks)

    def test_missing_data_file_starts_empty(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(load_tasks(Path(directory) / "missing.json"), [])

    def test_cli_add_and_list(self):
        with tempfile.TemporaryDirectory() as directory:
            data_file = str(Path(directory) / "tasks.json")

            self.assertEqual(main(["--data-file", data_file, "add", "Finish essay"]), 0)
            self.assertEqual(main(["--data-file", data_file, "list"]), 0)


if __name__ == "__main__":
    unittest.main()
