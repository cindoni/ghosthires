import unittest

from src.risk_score import score_jobs


def job(job_id="1", published="2026-12-01", board="example"):
    return {
        "source": "greenhouse", "board": board, "job_id": job_id,
        "title": "Software Engineer", "location": "Atlanta",
        "checked_at": "2026-12-26", "first_published": published,
    }


class TestRiskScore(unittest.TestCase):
    def test_recent_listing(self):
        self.assertEqual(score_jobs([job()])[0]["review_score"], 0)

    def test_age_thresholds(self):
        for date, points in [("2026-11-26", 15), ("2026-10-27", 30),
                             ("2026-09-27", 50)]:
            with self.subTest(date=date):
                self.assertEqual(score_jobs([job(published=date)])[0]["age_points"], points)

    def test_matching_ids(self):
        result = score_jobs([job(), job("2")])
        self.assertEqual(result[0]["match_points"], 20)

    def test_repeated_snapshot(self):
        self.assertEqual(score_jobs([job(), job()])[0]["match_points"], 0)

    def test_score_cap(self):
        jobs = [job(str(i), "2026-08-01") for i in range(5)]
        self.assertEqual(score_jobs(jobs)[0]["review_score"], 90)

    def test_separate_boards(self):
        self.assertEqual(score_jobs([job(), job("2", board="other")])[0]["match_points"], 0)


if __name__ == "__main__":
    unittest.main()
