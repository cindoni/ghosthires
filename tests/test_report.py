import json
import unittest
from pathlib import Path

from src.risk_score import score_jobs
from src.report import build_report


DEMO = Path(__file__).resolve().parents[1] / "data" / "demo_snapshot.json"


class TestReport(unittest.TestCase):
    def test_demo_scores(self):
        jobs = json.loads(DEMO.read_text(encoding="utf-8"))
        scores = {row["job_id"]: row["review_score"] for row in score_jobs(jobs)}
        self.assertEqual(scores, {"1": 90, "2": 70, "3": 40, "4": 30, "5": 0, "6": 15})

    def test_report_counts_unique_listings(self):
        jobs = json.loads(DEMO.read_text(encoding="utf-8"))
        report = build_report(jobs)
        self.assertIn("Snapshot rows: 7", report)
        self.assertIn("Unique listings scored: 6", report)
        self.assertIn("Listings using first-seen age: 1", report)
        self.assertIn("█" * 18 + " 90/90", report)

    def test_empty_report(self):
        self.assertIn("Unique listings scored: 0", build_report([]))


if __name__ == "__main__":
    unittest.main()
