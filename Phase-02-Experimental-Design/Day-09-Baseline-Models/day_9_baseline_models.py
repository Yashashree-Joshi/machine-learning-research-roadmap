# -*- coding: utf-8 -*-
"""Day 9: Baseline Models
Compare a majority-class dummy classifier with logistic regression.
Run in Kaggle after attaching the Day 8 Titanic dataset.
"""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    f1_score, precision_score, recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = Path(
    "/kaggle/input/datasets/yashashree01/"
    "titanic-dataset-for-ml-research-roadmap/train.csv"
)
TARGET = "Survived"
RANDOM_STATE = 42

if not DATA_PATH.exists():
    raise FileNotFoundError(
        "train.csv not found. Attach the Day 8 Titanic dataset in Kaggle "
        "and update DATA_PATH to its actual location."
    )

data = pd.read_csv(DATA_PATH)
if TARGET not in data.columns:
    raise KeyError(f"Required target column {TARGET!r} is missing.")

# Use features plausibly available before the survival outcome.
candidate_features = [
    "Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"
]
features = [column for column in candidate_features if column in data.columns]
if not features:
    raise ValueError("No expected input features were found.")

X = data[features].copy()
y = data[TARGET].copy()

# Exclude rows with missing target labels; do not impute the target.
valid_target = y.notna()
X = X.loc[valid_target]
y = y.loc[valid_target].astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y
)

numeric_features = X_train.select_dtypes(include=["number"]).columns.tolist()
categorical_features = [
    column for column in X_train.columns if column not in numeric_features
]

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore")),
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features),
])

models = {
    "Majority-class dummy": DummyClassifier(strategy="most_frequent"),
    "Logistic regression": Pipeline([
        ("preprocessing", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000)),
    ]),
}

results = []
for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions, zero_division=0),
        "Recall": recall_score(y_test, predictions, zero_division=0),
        "F1": f1_score(y_test, predictions, zero_division=0),
    })

    print(f"\n{name}")
    print("Confusion matrix (labels 0, 1):")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))
    print("Classification report:")
    print(classification_report(y_test, predictions, zero_division=0))

comparison = pd.DataFrame(results).set_index("Model")
print("\nHeld-out test-set comparison:")
print(comparison.round(4).to_string())

print("\nExperiment details")
print("Features:", features)
print("Training observations:", len(X_train))
print("Test observations:", len(X_test))
print("Random state:", RANDOM_STATE)
print("Split: 80% train / 20% test, stratified by target")
print("\nInterpret results alongside class distribution and limitations.")
