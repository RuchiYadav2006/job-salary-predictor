"""
src/train_model.py

Full training pipeline:
  1. Load + clean data (via src.cleaning.load_and_clean)
  2. Build a ColumnTransformer + Pipeline (preprocessing baked into the model object)
  3. Train and compare 3 regressors: Linear Regression, Random Forest, XGBoost
  4. Save the best model + its preprocessing pipeline to model.pkl
  5. Save per-model metrics to model_comparison.csv

Run with:
    python src/train_model.py
"""

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from xgboost import XGBRegressor

from cleaning import load_and_clean  # run as `python src/train_model.py` from project root won't find this —
                                       # see note at bottom of file about how to run this script correctly

# ---- Config -----------------------------------------------------------
# Change this to "data/scraped_jobs.csv" once the scraper is validated and
# you want to retrain on real data (Remaining Task #3 from the handoff doc).
DATA_PATH = "data/jobs.csv"
RANDOM_SEED = 42

NUMERIC_FEATURES = ["experience_years"]
CATEGORICAL_FEATURES = ["job_title", "location", "company_size"]
TEXT_FEATURE = "required_skills"
TARGET = "salary_lpa"


def build_preprocessor() -> ColumnTransformer:
    """
    TODO (Day 3): Build and return a ColumnTransformer with three branches:

      ("num", StandardScaler(), NUMERIC_FEATURES)
      ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES)
      ("text", TfidfVectorizer(max_features=60), TEXT_FEATURE)

    Note: ColumnTransformer expects the text column transformer to receive
    a 1D iterable of strings, not a DataFrame slice — when you pass a single
    column name as a string (not a list) for the text branch, sklearn passes
    it as a 1D array automatically, which is what TfidfVectorizer wants.
    For the other two branches, pass the column lists (NUMERIC_FEATURES,
    CATEGORICAL_FEATURES) since those transformers expect 2D input.
    """
    raise NotImplementedError("Fill this in on Day 3")


def build_models() -> dict:
    """
    TODO (Day 3): Return a dict of {model_name: estimator_instance}, e.g.:

    {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(random_state=RANDOM_SEED),
        "XGBoost": XGBRegressor(
            n_estimators=200, max_depth=3, learning_rate=0.1,
            random_state=RANDOM_SEED
        ),
    }

    Keep random_state=RANDOM_SEED on every model that supports it, per the
    handoff doc's reproducibility convention.
    """
    raise NotImplementedError("Fill this in on Day 3")


def evaluate(y_true, y_pred) -> dict:
    """
    TODO (Day 3): Return a dict with keys MAE, RMSE, R2.
    Note: mean_squared_error's `squared` param was removed in recent
    sklearn versions — compute RMSE as np.sqrt(mean_squared_error(...))
    to be version-safe.
    """
    raise NotImplementedError("Fill this in on Day 3")


def main():
    df = load_and_clean(DATA_PATH)
    feature_columns = NUMERIC_FEATURES + CATEGORICAL_FEATURES + [TEXT_FEATURE]

    X = df[feature_columns]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_SEED
    )

    preprocessor = build_preprocessor()
    models = build_models()

    results = []
    fitted_pipelines = {}

    for name, model in models.items():
        # TODO (Day 3): Build pipeline = Pipeline([("preprocess", preprocessor), ("model", model)])
        # Fit on X_train/y_train, predict on X_test, evaluate(), and append
        # a results dict {"model": name, **metrics} to `results`.
        # Store the fitted pipeline in fitted_pipelines[name] so you can
        # retrieve the best one after comparing.
        raise NotImplementedError("Fill this in on Day 3")

    results_df = pd.DataFrame(results)
    print(results_df)
    results_df.to_csv("model_comparison.csv", index=False)

    # TODO (Day 3): Pick the best model by lowest MAE (or highest R2 — pick
    # one consistently and note it in the README). Save a dict with keys
    # pipeline, model_name, feature_columns, metrics to model.pkl via joblib.dump().
    #
    # best_name = results_df.sort_values("MAE").iloc[0]["model"]
    # joblib.dump({
    #     "pipeline": fitted_pipelines[best_name],
    #     "model_name": best_name,
    #     "feature_columns": feature_columns,
    #     "metrics": results_df.set_index("model").loc[best_name].to_dict(),
    # }, "model.pkl")
    # print(f"Saved best model ({best_name}) to model.pkl")


if __name__ == "__main__":
    main()

# NOTE on running this script:
# `from cleaning import load_and_clean` assumes you run this with src/ as the
# working directory, OR that src/ is on the Python path. The simplest fix:
# run it as a module from the project root:
#     python -m src.train_model
# (and change the import above to `from src.cleaning import load_and_clean`
# if you go this route). Either convention works — pick one and be
# consistent with app.py's import of cleaning.py too. We'll lock this in
# on Day 3 once we're actually running it and can see which errors out.
