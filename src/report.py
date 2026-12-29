import argparse
import json
from pathlib import Path

from src.risk_score import score_jobs


def build_report(jobs):
    results = score_jobs(jobs)
    lines = [
        "# Listing review summary",
        "",
        f"- Snapshot rows: {len(jobs)}",
        f"- Unique listings scored: {len(results)}",
        f"- Listings with matching IDs: {sum(job['matching_ids'] > 0 for job in results)}",
        f"- Listings using first-seen age: {sum(job['age_basis'] == 'first_seen' for job in results)}",
        "",
        "## Review scores",
        "",
        "Each block represents five review points (maximum 90).",
        "",
        "```text",
    ]
    for job in results:
        score = job["review_score"]
        label = f"{job['source']}/{job['board']}/{job['job_id']}"
        lines.append(f"{label} | {'█' * (score // 5):18} {score:2d}/90")
    lines.extend(["```", "", "## Listing scores", "",
                  "| Source / Board / Job ID | Age (days) | Matching IDs | Score (/90) |",
                  "| --- | ---: | ---: | ---: |"])
    for job in results:
        # Keep the table usable even when imported IDs contain Markdown separators.
        job_id = f"{job['source']}/{job['board']}/{job['job_id']}"
        job_id = job_id.replace("|", "\\|").replace("\n", " ")
        lines.append(
            f"| {job_id} | {job['age_days']} | {job['matching_ids']} | {job['review_score']} |"
        )
    lines.extend(["", "Scores are review signals, not probabilities or proof of ghost jobs.", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Summarize listing review scores")
    parser.add_argument("snapshots", nargs="+", type=Path)
    args = parser.parse_args()
    jobs = []
    for path in args.snapshots:
        jobs.extend(json.loads(path.read_text(encoding="utf-8")))
    print(build_report(jobs), end="")
