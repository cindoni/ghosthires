import unittest

from src.analyze_age import analyze_age


def job(checked, published=None, board="example"):
    return {
        "source": "greenhouse", "board": board, "job_id": "1",
        "title": "Software Engineer", "checked_at": checked,
        "first_published": published,
    }


class TestAnalyzeAge(unittest.TestCase):
    def test_publication_date(self):
        result = analyze_age([job("2026-12-01", "2026-11-01")])[0]
        self.assertEqual(result["age_days"], 30)
        self.assertEqual(result["age_basis"], "first_published")

    def test_first_seen_fallback(self):
        result = analyze_age([job("2026-12-10"), job("2026-12-01")])[0]
        self.assertEqual(result["age_days"], 9)
        self.assertEqual(result["age_basis"], "first_seen")

    def test_invalid_publication_date(self):
        result = analyze_age([job("2026-12-01", "invalid")])[0]
        self.assertEqual(result["age_days"], 0)

    def test_future_publication_date(self):
        result = analyze_age([job("2026-12-01", "2026-12-10")])[0]
        self.assertEqual(result["age_basis"], "first_seen")

    def test_separate_boards(self):
        self.assertEqual(len(analyze_age([
            job("2026-12-01"), job("2026-12-01", board="other")
        ])), 2)

    def test_invalid_check_date(self):
        self.assertEqual(analyze_age([job("invalid")]), [])


if __name__ == "__main__":
    unittest.main()
