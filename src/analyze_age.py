import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def parse_date(value):
    if not value:
        return None
    try:
        date = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if date.tzinfo is None:
            date = date.replace(tzinfo=timezone.utc)
        return date.astimezone(timezone.utc)
    except (ValueError, AttributeError):
        return None


def analyze_age(jobs):
    history = {}
    for job in jobs:
        checked = parse_date(job.get("checked_at"))
        if checked is None:
            continue
        key = (job["source"], job["board"], str(job["job_id"]))
        entry = history.setdefault(key, {
            "first_seen": checked, "last_seen": checked,
            "published": None, "title": job["title"],
        })
        entry["first_seen"] = min(entry["first_seen"], checked)
        if checked >= entry["last_seen"]:
            entry["last_seen"] = checked
            entry["title"] = job["title"]
        published = parse_date(job.get("first_published"))
        if published and published <= checked:
            previous = entry["published"]
            entry["published"] = min(previous, published) if previous else published

    results = []
    for (source, board, job_id), entry in history.items():
        start = entry["published"] or entry["first_seen"]
        results.append({
            "source": source,
            "board": board,
            "job_id": job_id,
            "title": entry["title"],
            "first_seen": entry["first_seen"].isoformat(),
            "last_seen": entry["last_seen"].isoformat(),
            "age_days": (entry["last_seen"] - start).days,
            "age_basis": "first_published" if entry["published"] else "first_seen",
        })
    return sorted(results, key=lambda job: -job["age_days"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze listing age from snapshots")
    parser.add_argument("snapshots", nargs="+", type=Path)
    args = parser.parse_args()
    jobs = []
    for path in args.snapshots:
        jobs.extend(json.loads(path.read_text(encoding="utf-8")))
    print(json.dumps(analyze_age(jobs), indent=2))
