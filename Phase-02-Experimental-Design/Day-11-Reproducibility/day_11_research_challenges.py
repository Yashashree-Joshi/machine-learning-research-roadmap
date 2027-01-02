"""Day 11 extension: dataset fingerprint and predefined multi-seed study.

Run from the repository root. The script checks the Kaggle dataset path,
then data/train.csv and train.csv. Set TITANIC_CSV to override these locations.
Outputs are written to artifacts/.
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
from pathlib import Path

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

if os.environ.get("TITANIC_CSV"):
    DATA_PATH = Path(os.environ["TITANIC_CSV"])
else:
    candidate_paths = [
        Path("/kaggle/input/datasets/yashashree01/titanic-dataset-for-ml-research-roadmap/train.csv"),
        Path("data/train.csv"),
        Path("train.csv"),
    ]
    DATA_PATH = next((path for path in candidate_paths if path.is_file()), candidate_paths[1])
TARGET = "Survived"
FEATURES = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]
SEEDS = [11, 23, 42, 57, 81]
TEST_SIZE = 0.20
OUTPUT_DIR = Path("artifacts")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_pipeline(numeric: list[str], categorical: list[str], seed: int) -> Pipeline:
    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocess = ColumnTransformer([
        ("numeric", numeric_pipe, numeric),
        ("categorical", categorical_pipe, categorical),
    ])
    return Pipeline([
        ("preprocessing", preprocess),
        ("classifier", LogisticRegression(max_iter=1000, random_state=seed)),
    ])


def main() -> None:
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}. Set TITANIC_CSV or place train.csv at data/train.csv."
        )

    raw = pd.read_csv(DATA_PATH)
    if TARGET not in raw.columns:
        raise ValueError(f"Required target column {TARGET!r} is missing.")

    selected = [name for name in FEATURES if name in raw.columns]
    if not selected:
        raise ValueError("None of the expected feature columns were found.")

    frame = raw[[TARGET, *selected]].dropna(subset=[TARGET]).copy()
    y = frame[TARGET].astype(int)
    X = frame[selected]
    if y.nunique() != 2:
        raise ValueError("This exercise expects a binary target with two classes.")

    numeric = X.select_dtypes(include=["number"]).columns.tolist()
    categorical = [name for name in selected if name not in numeric]
    rows: list[dict[str, float | int]] = []

    for seed in SEEDS:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=TEST_SIZE, random_state=seed, stratify=y
        )
        model = build_pipeline(numeric, categorical, seed)
        model.fit(X_train, y_train)
        predicted = model.predict(X_test)
        rows.append({
            "seed": seed,
            "train_rows": len(X_train),
            "test_rows": len(X_test),
            "accuracy": accuracy_score(y_test, predicted),
            "precision": precision_score(y_test, predicted, zero_division=0),
            "recall": recall_score(y_test, predicted, zero_division=0),
            "f1": f1_score(y_test, predicted, zero_division=0),
        })

    results = pd.DataFrame(rows)
    metric_columns = ["accuracy", "precision", "recall", "f1"]
    summary = {
        metric: {
            "mean": float(results[metric].mean()),
            "sample_std": float(results[metric].std(ddof=1)),
            "minimum": float(results[metric].min()),
            "maximum": float(results[metric].max()),
        }
        for metric in metric_columns
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results_path = OUTPUT_DIR / "day_11_five_seed_results.csv"
    summary_path = OUTPUT_DIR / "day_11_five_seed_summary.json"
    results.to_csv(results_path, index=False)

    report = {
        "experiment": "Day 11 predefined five-seed sensitivity exercise",
        "dataset": {
            "file_name": DATA_PATH.name,
            "sha256": sha256_file(DATA_PATH),
            "rows_after_target_filter": int(len(frame)),
            "target": TARGET,
            "features": selected,
        },
        "protocol": {
            "seeds": SEEDS,
            "test_size": TEST_SIZE,
            "split": "stratified holdout; a new split is created for each seed",
            "model": "LogisticRegression(max_iter=1000)",
            "numeric_preprocessing": ["median imputation", "standard scaling"],
            "categorical_preprocessing": ["most-frequent imputation", "one-hot encoding"],
            "metrics": metric_columns,
        },
        "summary": summary,
        "environment": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "scikit_learn": sklearn.__version__,
        },
        "outputs": [str(results_path), str(summary_path)],
        "interpretation_note": (
            "Each seed creates a different holdout split. Variation therefore reflects "
            "both sample composition and any model randomness, not model randomness alone. "
            "This is a sensitivity exercise, not cross-validation or a confidence interval."
        ),
    }
    summary_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("Dataset SHA-256:", report["dataset"]["sha256"])
    print("\nPer-seed results:")
    print(results.to_string(index=False, float_format=lambda value: f"{value:.4f}"))
    print("\nMetric summary (mean and sample standard deviation):")
    print(pd.DataFrame(summary).T.to_string(float_format=lambda value: f"{value:.4f}"))
    print(f"\nSaved: {results_path}")
    print(f"Saved: {summary_path}")


if __name__ == "__main__":
    main()
