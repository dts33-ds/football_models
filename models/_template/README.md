# Model Name

- **League / Scope:** College / NFL / Both
- **Status:** Idea | In Progress | Validated | Shared
- **Owner:** Your Name
- **Model Card:** `docs/models/<model_name>.md`

## Objective

Briefly state the football question this model answers and how a coaching staff, front office, or scouting department would use it.

## Data Sources

- Source 1 (seasons covered, key caveats)

## Directory Layout

- `config.yaml` — Experiment configuration (seasons, features, hyperparameters)
- `notebooks/` — Exploratory analysis, feature checks, and error diagnostics
- `src/` — Reproducible training, evaluation, and inference scripts
- `artifacts/` — Saved model binaries (gitignored)

## How to Run

```bash
# Example:
# python models/<model_name>/src/train.py --config models/<model_name>/config.yaml
```

## Key Results

Summarize headline out-of-sample metrics and link to shareable outputs in `results/`.
