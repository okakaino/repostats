# repostats
A command-line tool that summarizes any GitHub user's public repository stats.

## Demo
```
$ repostats torvalds
──────────────────────────────────
GitHub stats for torvalds
──────────────────────────────────
Total stars:   248,317
Top language:  C
Most starred:  linux (235,957 ⭐)
──────────────────────────────────
(from cache)
```
## Features
- Fetches & aggregates repo stats from the GitHub API
- Local caching so repeat lookups are instant
- Graceful error handling (unknown users, network failures)
- Fully unit-tested

## Installation
Requires uv, a Python package and project manager: <https://docs.astral.sh/uv/>
```bash
git clone https://github.com/okakaino/repostats.git
cd repostats
uv sync
```

## Usage
```bash
uv run repostats <username>
```

## Tests
```bash
uv run pytest
```

## How it works
The project is split into focused, single-responsibility modules:
- `api` — fetches data from the GitHub API
- `stats` — pure functions that compute the statistics
- `cache` — reads/writes the local JSON cache
- `display` — formats the output for the terminal

## Limitations
- Fetches only the first 30 repositories (GitHub's API default — pagination isn't implemented yet)
- Unauthenticated requests are rate-limited to 60/hour