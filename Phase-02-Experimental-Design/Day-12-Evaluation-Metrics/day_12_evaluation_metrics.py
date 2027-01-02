"""Day 12: Evaluation Metrics — Titanic binary classification.

Run after attaching the same Titanic train.csv used in earlier chapters.
Set TITANIC_CSV to override the default Kaggle/local path.
"""
from pathlib import Path
import os

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, average_precision_score, balanced_accuracy_score,
    classification_report, confusion_matrix, ConfusionMatrixDisplay,
    f1_score, precision_score, recall_score, roc_auc_score,
    RocCurveDisplay, PrecisionRecallDisplay,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = Path(os.environ.get(
    "TITANIC_CSV",
    "/kaggle/input/datasets/yashashree01/titanic-dataset-for-ml-research-roadmap/train.csv"
))
TARGET = "Survived"
POSITIVE_CLASS = 1
RANDOM_STATE = 42
TEST_SIZE = 0.20
THRESHOLD = 0.50

if not DATA_PATH.is_file():
    alternatives = [Path("data/train.csv"), Path("train.csv")]
    DATA_PATH = next((path for path in alternatives if path.is_file()), DATA_PATH)
if not DATA_PATH.is_file():
    raise FileNotFoundError(
        "Titanic train.csv not found. Attach the Day 8 dataset or set TITANIC_CSV."
    )

raw = pd.read_csv(DATA_PATH)
if TARGET not in raw.columns:
    raise ValueError(f"Required target column {TARGET!r} is missing.")

candidate_features = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]
features = [column for column in candidate_features if column in raw.columns]
if not features:
    raise ValueError("None of the expected feature columns were found.")

data = raw[[TARGET, *features]].dropna(subset=[TARGET]).copy()
X = data[features]
y = data[TARGET].astype(int)
if set(y.unique()) != {0, 1}:
    raise ValueError("This chapter expects binary Survived labels 0 and 1.")

print("Dataset:", DATA_PATH)
print("Rows:", len(data))
print("Class counts:")
print(y.value_counts().sort_index().rename(index={0: "Did not survive", 1: "Survived"}))
print("Positive class:", POSITIVE_CLASS)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
)

numeric_features = X_train.select_dtypes(include=["number"]).columns.tolist()
categorical_features = [c for c in features if c not in numeric_features]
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
model = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
])
model.fit(X_train, y_train)

probabilities = model.predict_proba(X_test)[:, list(model.classes_).index(POSITIVE_CLASS)]
predictions = (probabilities >= THRESHOLD).astype(int)

tn, fp, fn, tp = confusion_matrix(y_test, predictions, labels=[0, 1]).ravel()
specificity = tn / (tn + fp) if (tn + fp) else float("nan")
metrics = {
    "accuracy": accuracy_score(y_test, predictions),
    "balanced_accuracy": balanced_accuracy_score(y_test, predictions),
    "precision": precision_score(y_test, predictions, pos_label=POSITIVE_CLASS, zero_division=0),
    "recall_sensitivity": recall_score(y_test, predictions, pos_label=POSITIVE_CLASS, zero_division=0),
    "specificity": specificity,
    "f1": f1_score(y_test, predictions, pos_label=POSITIVE_CLASS, zero_division=0),
    "roc_auc": roc_auc_score(y_test, probabilities),
    "average_precision": average_precision_score(y_test, probabilities),
}

print("\nMetrics at threshold", THRESHOLD)
print(pd.Series(metrics).to_string(float_format=lambda value: f"{value:.4f}"))
print("\nConfusion matrix (rows=actual [0,1], columns=predicted [0,1]):")
print(confusion_matrix(y_test, predictions, labels=[0, 1]))
print("\nClassification report:")
print(classification_report(y_test, predictions, labels=[0, 1],
                            target_names=["Did not survive", "Survived"], zero_division=0))

threshold_rows = []
for threshold in [0.30, 0.50, 0.70]:
    threshold_predictions = (probabilities >= threshold).astype(int)
    threshold_rows.append({
        "threshold": threshold,
        "predicted_positive": int(threshold_predictions.sum()),
        "precision": precision_score(y_test, threshold_predictions, zero_division=0),
        "recall": recall_score(y_test, threshold_predictions, zero_division=0),
        "f1": f1_score(y_test, threshold_predictions, zero_division=0),
    })
threshold_table = pd.DataFrame(threshold_rows)
print("\nDescriptive threshold comparison (do not tune on final test set):")
print(threshold_table.to_string(index=False, float_format=lambda value: f"{value:.4f}"))

fig, axes = plt.subplots(1, 3, figsize=(17, 5))
ConfusionMatrixDisplay.from_predictions(
    y_test, predictions, labels=[0, 1],
    display_labels=["Did not survive", "Survived"], ax=axes[0], colorbar=False
)
RocCurveDisplay.from_predictions(y_test, probabilities, ax=axes[1])
PrecisionRecallDisplay.from_predictions(y_test, probabilities, ax=axes[2])
axes[0].set_title("Confusion Matrix")
axes[1].set_title("ROC Curve")
axes[2].set_title("Precision-Recall Curve")
plt.tight_layout()
plt.show()

print("\nInterpretation reminder: these are results from one stratified holdout split.")
print("Do not generalize beyond this experiment or select a threshold using this test set.")
