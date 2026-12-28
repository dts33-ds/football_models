# Model Card: <Model Name>

- **Version:** 0.1.0
- **League:** College / NFL / Both
- **Code:** `models/<model_name>/`
- **Results:** `results/<reports|figures|tables>/`

## 1. Football Problem & Intended Use

What decision or question does this model support? Who is the intended user (e.g., HC, OC/DC, pro scouting, college personnel)?

## 2. Data & Assumptions

- **Sources:** Datasets, providers, and season ranges
- **Unit of observation:** (e.g., play, drive, player-season, game)
- **Target variable:** Definition and how it is constructed
- **Key exclusions / caveats:** Garbage time, missing tracking data, rule changes, etc.

## 3. Methodology

- Features used and why they matter on the field
- Model family and key hyperparameters
- Link to any relevant technique notes in `docs/techniques/`

## 4. Validation Strategy

- Train / validation / test split (prefer season- or week-based splits to prevent leakage)
- Primary metrics and baselines compared against
- Calibration or slice checks (e.g., by down, quarter, conference, position)

## 5. Results & Football Interpretation

Key takeaways translated into plain football language. Link to exported figures/tables in `results/`.

## 6. Limitations & Next Steps

Known failure modes, sample-size constraints, and ideas for future iterations.
