# football_models

Data science models, research, and reusable Python utilities for college and NFL football analytics—structured to produce clear, reproducible insights suitable for sharing with teams.

## Repository Structure

```text
football_models/
├── data/                # Local datasets (raw, interim, processed — gitignored)
├── docs/                # Documentation & knowledge base
│   ├── models/          # Model cards (methodology, validation, limitations)
│   └── techniques/      # Notes on data science & football analytics methods
├── models/              # One self-contained directory per model project
│   └── _template/       # Starter template to copy for new models
├── research/            # Exploratory notebooks & literature/article notes
│   ├── literature/      # Paper summaries, references, key takeaways
│   └── notebooks/       # Shared exploratory analysis notebooks
├── results/             # Shareable outputs for college & NFL teams
│   ├── figures/         # Exported charts and visuals
│   ├── reports/         # Memos, briefs, slide decks, write-ups
│   └── tables/          # Summary CSVs, evaluation tables, rankings
├── src/
│   └── football_models/ # Shared, installable Python library
│       ├── config.py    # Central repository paths
│       ├── data/        # Data loading, cleaning, and caching helpers
│       ├── evaluation/  # Validation splits, metrics, calibration
│       ├── features/    # Reusable football feature engineering
│       └── viz/         # Consistent chart styling and plotting helpers
├── tests/               # Unit tests for the shared library
├── Makefile             # Common dev commands (install, test, lint, format)
└── pyproject.toml       # Package metadata and tool configuration
```

## Quick Start

1. **Install the shared library in editable mode** (along with dev tools):
   ```bash
   make install
   ```
   Or directly:
   ```bash
   pip install -e ".[dev]"
   ```
   With this installed, any script or notebook in `models/` or `research/` can simply run:
   ```python
   from football_models.config import DATA_DIR, RESULTS_DIR
   ```

2. **Start a new model project:**
   Copy `models/_template/` to `models/<model_name>/` (for example, `models/fourth_down_wp/`). See [models/README.md](models/README.md) for conventions.

3. **Document your work:**
   - Write a model card in `docs/models/` using [docs/models/_template.md](docs/models/_template.md).
   - Capture technique explanations in `docs/techniques/` using [docs/techniques/_template.md](docs/techniques/_template.md).

4. **Run tests & linting:**
   ```bash
   make test
   make lint
   ```

## License

See [LICENSE](LICENSE) for details.
