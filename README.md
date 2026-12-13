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

## Next steps

- Compare when matching listings appear and disappear
- Track how long listings stay active

Still in development. Initial scaffold created with AI assistance.
