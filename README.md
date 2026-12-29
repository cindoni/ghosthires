# GhostHires

A project I'm working on to analyze job listings and identify potential ghost jobs.

The goal is to look at how long job listings stay open and how often they get reposted. These patterns alone don't prove a job is fake.

## Current progress

- Sample job listing dataset
- Basic CSV data loading
- Initial tests
- Job listing API research
- Greenhouse API snapshots
- Basic duplicate and potential repost detection
- Job listing age analysis
- Initial review scoring
- Summary report and demo results

## Run locally

Requires Python 3.10 or newer.

```sh
python3 src/load_jobs.py
python3 -m unittest discover -s tests
```

The sample data is fictional and only used for testing.

## Save a job board snapshot

```sh
python3 src/greenhouse.py greenhouse
```

This saves a cleaned JSON snapshot in `data/snapshots`. The file name includes the board and the date it was checked.

Snapshots only include public job metadata. They show what was listed at that time, not whether a company was actively hiring. See [API notes](docs/data_sources.md).

## Check for potential reposts

```sh
python3 src/detect_reposts.py data/snapshots/*.json
```

This checks for listings with the same board, title and location but different job IDs. Seeing the same ID across multiple snapshots does not count as a repost. Matching listings could also be separate openings, so this is only a starting point.

## Check listing age

```sh
python3 src/analyze_age.py data/snapshots/*.json
```

This calculates listing age as of the last time we saw the job. If the original publication date is missing, it uses the first snapshot where the job appeared instead. That gives us a minimum observed age, not the actual posting age. Update timestamps are not used as publication dates. Gaps between snapshots do not prove the listing stayed open the entire time.

## Score listings

```sh
python3 -m src.risk_score data/snapshots/*.json
```

The score combines listing age (15 points at 30 days, 30 at 60, 50 at 90) and matching job IDs (20 points each, capped at 40). The maximum is 90. These weights are experimental and aren't probabilities. A low score can also mean we don't have enough history yet. Matching IDs may represent separate openings rather than reposts.

## View a sample report

```sh
python3 -m src.report data/demo_snapshot.json
```

I added a small fictional dataset so the whole analysis can be tried without making any API requests. The report includes a graph of the review scores and a breakdown of where the points came from. See [demo results](docs/demo_report.md).

All 26 unit tests passed during the initial report update. The API tests use mock responses, so they don't verify live API access.

## Next steps

- Collect more snapshots over time and compare when listings appear and disappear
- Check the scoring rules against real observations before drawing conclusions

Still in development. Initial scaffold created with AI assistance.
