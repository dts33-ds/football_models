# Results

Curated, shareable outputs produced by models in `models/`—ready to present to college and NFL staffs.

## Structure

- **`figures/`** — Publication-ready charts and visualizations (`.png`, `.svg`, `.pdf`). Consider grouping by model name (e.g., `figures/<model_name>/`).
- **`reports/`** — Executive briefs, scouting memos, slide decks, and written reports (`.md`, `.pdf`, `.html`).
- **`tables/`** — Clean summary CSVs, leaderboards, and evaluation metrics. Large binary tables (`.parquet`, `.feather`, `.db`) are gitignored automatically.

## Naming Convention

Prefix files with the model name or date when helpful:
- `figures/<model_name>/calibration_curve.png`
- `reports/2026_fourth_down_nfl_brief.pdf`
- `tables/<model_name>_season_metrics.csv`
