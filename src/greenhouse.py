import argparse
import json
import re
from urllib.request import urlopen
from datetime import datetime, timezone


def fetch_jobs(board):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", board):
        raise ValueError("Invalid board token")

    url = f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs"
    with urlopen(url, timeout=15) as response:
        data = json.load(response)

    jobs = data["jobs"]
    if not isinstance(jobs, list):
        raise ValueError("Expected a list of jobs")

    checked_at = datetime.now(timezone.utc).isoformat()
    return [
        {
            "source": "greenhouse",
            "board": board,
            "job_id": str(job["id"]),
            "title": job["title"],
            "url": job["absolute_url"],
            "first_published": job.get("first_published"),
            "updated_at": job.get("updated_at"),
            "checked_at": checked_at,
        }
        for job in jobs
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preview a public job board")
    parser.add_argument("board", help="Greenhouse board token")
    args = parser.parse_args()
    jobs = fetch_jobs(args.board)
    print(json.dumps(jobs[:5], indent=2))
    print(f"Total listings: {len(jobs)}")
