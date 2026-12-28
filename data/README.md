# Data

Local datasets used across projects. **Raw, interim, and processed data files are gitignored** so large or licensed football datasets (e.g., tracking data, play-by-play dumps, proprietary team data) are never accidentally committed.

## Subdirectories

- **`raw/`** — Immutable source files exactly as downloaded or received. Never edit these in place.
- **`interim/`** — Partially cleaned or joined intermediate datasets.
- **`processed/`** — Clean, modeling-ready tables shared across models.

## Best Practices

- Keep data download/build scripts in code (`src/football_models/data/` or a model's `src/`), not manual spreadsheets.
- Record data sources, schemas, and download dates if a dataset cannot be re-fetched automatically.
