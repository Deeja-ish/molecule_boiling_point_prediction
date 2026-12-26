# Molecular Boiling Point Regression

A synthetic molecular machine-learning project that predicts a compound's boiling point from tabular molecular descriptors.

The project covers data inspection, cleaning, leakage-safe train/validation/test splitting, baseline and regularized linear models, hyperparameter selection, residual analysis, feature selection, and persistence of the final Lasso pipeline.

## Dataset

- **Project ID:** P001
- **Synthetic data:** 5,100 molecules
- **Task:** Supervised regression
- **Target:** `boiling_point_c`
- **Raw data:** `data/d01_molecules_tabular.csv`
- **Cleaned data:** `data/cleaned_molecules.csv`
- **Dataset metadata:** `data/dataset_card.json`
- **Data dictionary:** `docs/data_dictionary.md`

The raw data includes missing values, duplicate molecule IDs, categorical misspellings, unit-bearing strings, negative TPSA values, and a small number of invalid target values.

## Project Structure

```text
P001_molecular_boiling_point_regression/
|-- data/
|   |-- d01_molecules_tabular.csv
|   |-- cleaned_molecules.csv
|   `-- dataset_card.json
|-- docs/
|   `-- data_dictionary.md
|-- models/
|   `-- best_lasso_model.pkl
|-- notebook/
|   `-- boiling_point_regression.ipynb
|-- src/
|   `-- cleaning.py
|-- tests/
|   `-- test_cleaning.py
`-- backend/
    |-- main.py
    |-- route.py
    `-- schema.py
```

## Cleaning Pipeline

The cleaning functions in `src/cleaning.py`:

- Remove duplicate rows by `molecule_id`
- Extract numeric values from unit-bearing molecular-weight and boiling-point strings
- Convert boiling-point values above 500 to Celsius
- Correct known misspellings in solubility, stability, and toxicity categories
- Replace negative topological polar surface area values with `NaN`
- Drop invalid boiling-point targets outside the valid range

## Model Workflow

The notebook uses molecule SMILES values as groups when splitting the data. This prevents records sharing the same molecular structure from appearing in multiple subsets.

The split is 80% training, 10% validation, and 10% testing.

Model candidates include:

- Dummy regressor baseline
- Linear regression
- Lasso
- Ridge
- Elastic Net

Numeric features are median-imputed and standardized. Categorical features are most-frequent-imputed and one-hot encoded. The Lasso model was tuned with cross-validation, then retrained on the combined training and validation sets before evaluation on the test set.

### Reported Results

The notebook output reports the following test results for the final Lasso model:

| Metric | Value |
|---|---:|
| MAE | 26.58 |
| MSE | 1841.85 |
| RMSE | 42.92 |
| R2 | 0.5996 |

The tuned Lasso validation run used an alpha of 0.1 and reported validation RMSE of approximately 35.25, MAE of 23.22, and R2 of 0.7386.

> Results can vary slightly if the notebook is rerun with a different data or library environment.

## Setup

Create and activate a virtual environment from the project directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Install the main project dependencies:

```powershell
python -m pip install pandas numpy matplotlib seaborn scikit-learn joblib jupyter pytest fastapi
```

## Run the Notebook

Open `notebook/boiling_point_regression.ipynb` in VS Code or Jupyter, set the notebook working directory to the project root if required, and run all cells.

The notebook:

1. Loads the raw dataset
2. Cleans and saves `data/cleaned_molecules.csv`
3. Performs grouped train/validation/test splits
4. Trains and compares models
5. Tunes regularized models
6. Evaluates the final Lasso model
7. Saves `models/best_lasso_model.pkl`

## Run Tests

```powershell
pytest -q
```

The cleaning tests verify duplicate removal, unit conversion, Kelvin conversion, category normalization, invalid TPSA handling, and invalid target removal.

## Reusing the Saved Model

```python
import joblib

model = joblib.load("models/best_lasso_model.pkl")
predictions = model.predict(your_feature_dataframe)
```

The input DataFrame must contain the feature columns used by the notebook, excluding `molecule_id`, `smiles`, `inchikey`, `raw_lab_notes`, `melting_point_c`, and `boiling_point_c`.

## Backend Status

The `backend/` directory is present for the planned FastAPI service, but `main.py`, `route.py`, and `schema.py` are currently placeholders. The repository does not yet expose prediction, health, dataset, training, feedback, or metrics endpoints.
