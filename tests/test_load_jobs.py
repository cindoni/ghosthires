import tempfile
import unittest
from pathlib import Path

from src.load_jobs import load_jobs


class TestLoadJobs(unittest.TestCase):
    def test_sample_data(self):
        jobs = load_jobs()
        self.assertEqual(len(jobs), 4)
        self.assertEqual(jobs[0]["title"], "Software Engineer")

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "jobs.csv"
            path.write_text("title,company\nEngineer,Example\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_jobs(path)

    def test_missing_value(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "jobs.csv"
            path.write_text(
                "job_id,company,title,posted_date,status\n"
                "1,,Engineer,2026-11-01,open\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                load_jobs(path)


if __name__ == "__main__":
    unittest.main()
