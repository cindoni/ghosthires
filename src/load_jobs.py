import csv
from pathlib import Path

REQUIRED_FIELDS = {"job_id", "company", "title", "posted_date", "status"}
DEFAULT_PATH = Path(__file__).resolve().parents[1] / "data" / "sample_jobs.csv"


def load_jobs(path=DEFAULT_PATH):
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not REQUIRED_FIELDS.issubset(reader.fieldnames or []):
            raise ValueError("Missing required job listing columns")

        jobs = []
        for row in reader:
            if any(not (row.get(field) or "").strip() for field in REQUIRED_FIELDS):
                raise ValueError(f"Missing value on line {reader.line_num}")
            jobs.append({field: row[field].strip() for field in reader.fieldnames})
        return jobs


if __name__ == "__main__":
    jobs = load_jobs()
    print(f"Loaded {len(jobs)} job listings")
    for job in jobs:
        print(f"{job['title']} - {job['company']} ({job['status']})")
