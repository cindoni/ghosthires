# Job listing APIs

## Greenhouse

Public job boards can be accessed without an API key.

Endpoint: https://boards-api.greenhouse.io/v1/boards/{token}/jobs

Useful fields: id, title, location, absolute_url and updated_at.
An updated date is not the original posting date. Keep first_published separately when available.

Docs: https://developers.greenhouse.io/job-board.html

## Lever

Endpoint: https://api.lever.co/v0/postings/{site}?mode=json

Public listings are available as JSON. Useful for tracking posting IDs, titles and links. Date availability needs to be checked before using this source.

Docs: https://github.com/lever/postings-api

## Plan

Start with Greenhouse since the response has a consistent jobs array. Store the board token, job ID, title, URL, source timestamps and the time we checked the board.

Compare successful snapshots over time. A failed request should not count as a removed listing. A long-running listing is not proof of a ghost job.

Only collect public listing metadata and keep requests infrequent.
