import argparse
import json
from collections import defaultdict
from pathlib import Path


def normalize(value):
    return " ".join(value.casefold().split())


def find_matches(jobs):
    groups = defaultdict(set)
    for job in jobs:
        key = (
            normalize(job["source"]),
            normalize(job["board"]),
            normalize(job["title"]),
            normalize(job.get("location") or ""),
        )
        if key[2]:
            groups[key].add(str(job["job_id"]))

    return [
        {"source": source, "board": board, "title": title,
         "location": location, "job_ids": sorted(ids)}
        for (source, board, title, location), ids in sorted(groups.items())
        if len(ids) > 1
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find possible reposts or duplicate listings")
    parser.add_argument("snapshots", nargs="+", type=Path)
    args = parser.parse_args()
    jobs = []
    for path in args.snapshots:
        jobs.extend(json.loads(path.read_text(encoding="utf-8")))

    matches = find_matches(jobs)
    print(json.dumps(matches, indent=2))
    print(f"Found {len(matches)} potential matches")
