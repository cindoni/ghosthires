import argparse
import json
from pathlib import Path

from src.analyze_age import analyze_age, parse_date
from src.detect_reposts import find_matches, normalize


def score_jobs(jobs):
    valid = [job for job in jobs if parse_date(job.get("checked_at"))]
    matches = {}
    for group in find_matches(valid):
        for job_id in group["job_ids"]:
            key = (group["source"], group["board"], job_id)
            matches.setdefault(key, set()).update(group["job_ids"])

    results = []
    for job in analyze_age(valid):
        age = job["age_days"]
        age_points = 50 if age >= 90 else 30 if age >= 60 else 15 if age >= 30 else 0
        key = (normalize(job["source"]), normalize(job["board"]), job["job_id"])
        related = len(matches.get(key, set()) - {job["job_id"]})
        match_points = min(related * 20, 40)
        results.append({
            **job,
            "matching_ids": related,
            "age_points": age_points,
            "match_points": match_points,
            "review_score": age_points + match_points,
        })
    return sorted(results, key=lambda job: -job["review_score"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Rank listings for further review")
    parser.add_argument("snapshots", nargs="+", type=Path)
    args = parser.parse_args()
    jobs = []
    for path in args.snapshots:
        jobs.extend(json.loads(path.read_text(encoding="utf-8")))
    print(json.dumps(score_jobs(jobs), indent=2))
