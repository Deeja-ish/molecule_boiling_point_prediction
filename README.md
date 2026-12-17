# P001  Molecular Boiling Point Regression

## Project Overview
- **Section**: A: Classical Supervised Learning
- **Target Model Family**: Linear Regression, Ridge, Lasso, ElasticNet
- **Recommended Backend**: FastAPI
- **Synthetic Dataset(s)**: D1
- **Goal**: Predict boiling point from molecular descriptors.
- **Domain / Physical Chemistry Focus**: Structure-property relationships

## How to Generate the Dataset
From this project folder:
```bash
python generate_dataset.py
```

### Optional CLI Arguments
```bash
# Generate a larger dataset with heavier real-world corruption
python generate_dataset.py --rows 10000 --messiness 1.5 --seed 2026

# Generate a clean benchmark version (messiness=0.0) to compare preprocessing impact
python generate_dataset.py --messiness 0.0 --output-dir ./data_clean
```



## Real-World Messiness Injected
To prepare you for production ML and backend data validation, this generator intentionally injects:
- Missing values (`NaN`) and non-standard string sentinels (`"N/A"`, `"?"`, `"--"`, `"pending"`).
- Typographical errors, inconsistent casing, and leading/trailing whitespace in categorical fields.
- Mixed-unit numeric strings (e.g., Kelvin mixed into Celsius, `atm` in `bar`, currency strings) where applicable.
- Extreme/unphysical sensor or measurement outliers and near-duplicate records with measurement jitter.
- Unstructured technician free-text remarks (`raw_lab_notes`), noisy timestamps, or visual blur/overexposure (for image datasets).

## Leakage-Safe Splitting Strategy
- **D1**: Group/Scaffold-aware split by `molecule_id` (after deduplicating near-duplicates) to prevent data leakage.

## Required Evaluation Metrics
Report all relevant metrics before deploying your API:
- **MAE, RMSE, R², MAPE (plus prediction interval coverage if modeling uncertainty)**

## Standard Backend API Contract Checklist
- `GET /health` — Service & model readiness check
- `GET /model/card` — Model version, training metrics, input schema
- `POST /predict` — Single validated inference request
- `POST /predict/batch` — Batch inference endpoint
- `GET /dataset/info` — Active dataset version & schema from `dataset_card.json`
- `POST /feedback` — Operator feedback logging for monitoring
- `POST /train` — Protected retraining trigger
- `GET /metrics` — Service & model telemetry
