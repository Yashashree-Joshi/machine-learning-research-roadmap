"""Day 11: Reproducibility — record a reproducible Titanic baseline run.

The script checks the Kaggle dataset path, then data/train.csv and train.csv.
Set TITANIC_CSV to override these locations. Outputs are saved under artifacts/.
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import random
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEED = 42
TEST_SIZE = 0.20
TARGET = "Survived"
CANDIDATE_FEATURES = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]
if os.environ.get("TITANIC_CSV"):
    DATA_PATH = Path(os.environ["TITANIC_CSV"])
else:
    candidate_paths = [
        Path("/kaggle/input/datasets/yashashree01/titanic-dataset-for-ml-research-roadmap/train.csv"),
        Path("data/train.csv"),
        Path("train.csv"),
    ]
    DATA_PATH = next((path for path in candidate_paths if path.is_file()), candidate_paths[1])
OUTPUT_DIR = Path("artifacts")


def set_seeds(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_pipeline(numeric_features: list[str], categorical_features: list[str]) -> Pipeline:
    numeric = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocessing = ColumnTransformer([
        ("numeric", numeric, numeric_features),
        ("categorical", categorical, categorical_features),
    ])
    return Pipeline([
        ("preprocessing", preprocessing),
        ("classifier", LogisticRegression(max_iter=1000, random_state=SEED)),
    ])


def main() -> None:
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Titanic CSV not found at {DATA_PATH}. Set TITANIC_CSV or place the file at data/train.csv."
        )

    set_seeds(SEED)
    raw = pd.read_csv(DATA_PATH)
    if TARGET not in raw.columns:
        raise ValueError(f"Required target column {TARGET!r} is missing.")

    features = [column for column in CANDIDATE_FEATURES if column in raw.columns]
    if not features:
        raise ValueError("None of the expected Titanic feature columns were found.")

    data = raw[[TARGET, *features]].dropna(subset=[TARGET]).copy()
    y = data[TARGET].astype(int)
    X = data[features].copy()
    if y.nunique() < 2:
        raise ValueError("The target must contain at least two classes for stratified classification.")

    numeric_features = X.select_dtypes(include=["number"]).columns.tolist()
    categorical_features = [column for column in features if column not in numeric_features]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=SEED, stratify=y
    )

    model = build_pipeline(numeric_features, categorical_features)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    metrics = {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "precision": float(precision_score(y_test, predictions, zero_division=0)),
        "recall": float(recall_score(y_test, predictions, zero_division=0)),
        "f1": float(f1_score(y_test, predictions, zero_division=0)),
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    model_path = OUTPUT_DIR / "day_11_titanic_pipeline.joblib"
    manifest_path = OUTPUT_DIR / "day_11_run_manifest.json"
    joblib.dump(model, model_path)

    manifest = {
        "experiment": "Day 11 reproducible Titanic Logistic Regression baseline",
        "dataset": {
            "file_name": DATA_PATH.name,
            "sha256": sha256_file(DATA_PATH),
            "rows_after_target_filter": int(len(data)),
            "columns_used": [TARGET, *features],
        },
        "protocol": {
            "target": TARGET,
            "features": features,
            "split": "stratified train/test holdout",
            "test_size": TEST_SIZE,
            "random_seed": SEED,
            "model": "LogisticRegression(max_iter=1000)",
            "numeric_preprocessing": ["median imputation", "standard scaling"],
            "categorical_preprocessing": ["most-frequent imputation", "one-hot encoding"],
            "metrics": list(metrics.keys()),
        },
        "sample_counts": {
            "train": int(len(X_train)),
            "test": int(len(X_test)),
        },
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "scikit_learn": sklearn.__version__,
            "joblib": joblib.__version__,
        },
        "metrics": metrics,
        "artifacts": {
            "model": str(model_path),
            "manifest": str(manifest_path),
        },
        "limitations": [
            "A single holdout split does not establish robustness.",
            "Identical results across different platforms or library versions are not guaranteed.",
            "The dataset hash identifies file contents but does not establish provenance or data quality.",
        ],
    }
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print("Reproducibility record created.")
    print(f"Dataset SHA-256: {manifest['dataset']['sha256']}")
    print(f"Training rows: {len(X_train)} | Test rows: {len(X_test)}")
    print("Metrics:")
    print(pd.Series(metrics).to_string(float_format=lambda value: f"{value:.4f}"))
    print(f"Model: {model_path}")
    print(f"Manifest: {manifest_path}")
    print("These metrics describe this run only; assess robustness with additional predefined runs.")


if __name__ == "__main__":
    main()
