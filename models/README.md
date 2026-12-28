# Models

Each distinct football model lives in its own subdirectory inside `models/`. Keeping models self-contained makes it easy to reproduce experiments, iterate independently, and share specific projects without clutter.

## Starting a New Model

1. Copy the starter template:
   ```bash
   cp -r models/_template models/<model_name>
   ```
   Use short, descriptive `snake_case` names (for example: `expected_points`, `fourth_down_wp`, `pass_rush_grade`, `cfb_nfl_draft_projection`).

2. Fill in `models/<model_name>/README.md` with the problem statement, target audience (college vs. NFL), data sources, and how to run it.

3. Configure hyperparameters, season ranges, and feature flags in `config.yaml`.

4. Reuse shared code from `football_models` (`src/football_models/`) instead of duplicating logic across models. Move utilities into `src/football_models/` once a second model needs them.

5. Save local binary artifacts (model weights, pickles, checkpoints) in `artifacts/` (gitignored automatically).

6. Publish final, shareable outputs (charts, summary tables, briefs) to `results/` and write the model card in `docs/models/<model_name>.md`.
