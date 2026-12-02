# GhostHires

A project I'm working on to analyze job listings and identify potential ghost jobs.

The goal is to look at how long job listings stay open and how often they get reposted. These patterns alone don't prove a job is fake.

## Current progress

- Sample job listing dataset
- Basic CSV data loading
- Initial tests
- Job listing API research
- Basic Greenhouse API client

## Run locally

Requires Python 3.10 or newer.

```sh
python3 src/load_jobs.py
python3 -m unittest discover -s tests
```

The sample data is fictional and only used for testing.

## Preview a job board

```sh
python3 src/greenhouse.py greenhouse
```

This previews up to five listings from a public board. It does not save any data yet. See [API notes](docs/data_sources.md).

## Next steps

- Test the API client and save job listing snapshots
- Check for duplicate and reposted listings
- Track how long listings stay active

Still in development. Initial scaffold created with AI assistance.
