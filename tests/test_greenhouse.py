import io
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from src.greenhouse import fetch_jobs, save_snapshot


class TestGreenhouse(unittest.TestCase):
    def setUp(self):
        self.checked_at = datetime(2026, 12, 8, 15, 30, tzinfo=timezone.utc)
        self.response = {
            "jobs": [
                {
                    "id": 42,
                    "title": "  Software Engineer  ",
                    "location": {"name": "  New York, NY  "},
                    "absolute_url": " https://example.com/jobs/42 ",
                    "first_published": "2026-12-01T09:00:00-05:00",
                    "updated_at": "2026-12-07T12:00:00-05:00",
                }
            ]
        }

    @patch("src.greenhouse.urlopen")
    def test_fetch_jobs_keeps_selected_clean_fields(self, mock_urlopen):
        mock_urlopen.return_value = io.StringIO(json.dumps(self.response))

        jobs = fetch_jobs("example", self.checked_at)

        self.assertEqual(jobs[0]["job_id"], "42")
        self.assertEqual(jobs[0]["title"], "Software Engineer")
        self.assertEqual(jobs[0]["location"], "New York, NY")
        self.assertEqual(jobs[0]["checked_at"], "2026-12-08T15:30:00+00:00")

    def test_rejects_invalid_board_token(self):
        with self.assertRaises(ValueError):
            fetch_jobs("not/a/board", self.checked_at)

    def test_saves_a_dated_snapshot(self):
        jobs = [
            {"job_id": "9", "title": "Second"},
            {"job_id": "2", "title": "First"},
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = save_snapshot(jobs, "example", self.checked_at, directory)
            saved_jobs = json.loads(Path(path).read_text(encoding="utf-8"))

        self.assertEqual(path.name, "example_2026-12-08.json")
        self.assertEqual([job["job_id"] for job in saved_jobs], ["2", "9"])


if __name__ == "__main__":
    unittest.main()
