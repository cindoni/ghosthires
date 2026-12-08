import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen


DEFAULT_SNAPSHOT_DIR = Path(__file__).resolve().parents[1] / "data" / "snapshots"


def clean_job(job, board, checked_at):
    location = job.get("location") or {}
    return {
        "source": "greenhouse",
        "board": board,
        "job_id": str(job["id"]),
        "title": job["title"].strip(),
        "location": (location.get("name") or "").strip(),
        "url": job["absolute_url"].strip(),
        "first_published": job.get("first_published"),
        "updated_at": job.get("updated_at"),
        "checked_at": checked_at.isoformat(),
    }


def fetch_jobs(board, checked_at=None):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", board):
        raise ValueError("Invalid board token")

    checked_at = checked_at or datetime.now(timezone.utc)
    url = f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs"
    with urlopen(url, timeout=15) as response:
        data = json.load(response)

    jobs = data["jobs"]
    if not isinstance(jobs, list):
        raise ValueError("Expected a list of jobs")

    return [clean_job(job, board, checked_at) for job in jobs]


def save_snapshot(jobs, board, checked_at, output_dir=DEFAULT_SNAPSHOT_DIR):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"{board}_{checked_at.date().isoformat()}.json"
    cleaned_jobs = sorted(jobs, key=lambda job: job["job_id"])
    path.write_text(json.dumps(cleaned_jobs, indent=2) + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Save a public job board snapshot")
    parser.add_argument("board", help="Greenhouse board token")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_SNAPSHOT_DIR,
        help="Folder for dated JSON snapshots",
    )
    args = parser.parse_args()
    checked_at = datetime.now(timezone.utc)
    jobs = fetch_jobs(args.board, checked_at)
    path = save_snapshot(jobs, args.board, checked_at, args.output_dir)
    print(f"Saved {len(jobs)} listings to {path}")
