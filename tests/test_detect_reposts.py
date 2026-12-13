import unittest

from src.detect_reposts import find_matches


def job(job_id, title="Software Engineer", board="example", location="Atlanta"):
    return {
        "source": "greenhouse",
        "board": board,
        "job_id": job_id,
        "title": title,
        "location": location,
    }


class TestFindMatches(unittest.TestCase):
    def test_matching_titles_with_different_ids(self):
        matches = find_matches([job("1"), job("2", " software  ENGINEER ")])
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["job_ids"], ["1", "2"])

    def test_same_id_across_snapshots(self):
        self.assertEqual(find_matches([job("1"), job("1")]), [])

    def test_different_boards(self):
        self.assertEqual(find_matches([job("1"), job("2", board="other")]), [])

    def test_different_locations(self):
        self.assertEqual(find_matches([job("1"), job("2", location="Boston")]), [])

    def test_different_titles(self):
        self.assertEqual(find_matches([job("1"), job("2", "Data Engineer")]), [])


if __name__ == "__main__":
    unittest.main()
