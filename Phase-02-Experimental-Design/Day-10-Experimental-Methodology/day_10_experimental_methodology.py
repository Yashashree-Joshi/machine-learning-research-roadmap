"""Day 10: Experimental Methodology — controlled feature comparison on Titanic.

Expected dataset: Kaggle Titanic train.csv at data/train.csv, or set TITANIC_CSV.
Compare Logistic Regression with core features versus core features plus Fare.
Both conditions use the same stratified split and training-only preprocessing.
This is an experimental-design demonstration, not a claim that Fare improves results.
"""
from pathlib import Path
import os
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

if os.environ.get("TITANIC_CSV"):
    CSV_PATH = Path(os.environ["TITANIC_CSV"])
else:
    candidate_paths = [
        Path("/kaggle/input/datasets/yashashree01/titanic-dataset-for-ml-research-roadmap/train.csv"),
        Path("data/train.csv"),
        Path("train.csv"),
    ]
    CSV_PATH = next((path for path in candidate_paths if path.is_file()), candidate_paths[0])
TARGET = "Survived"
CORE_NUMERIC = ["Age", "SibSp", "Parch"]
CORE_CATEGORICAL = ["Pclass", "Sex", "Embarked"]
EXTRA_FEATURE = "Fare"
RANDOM_STATE = 42
TEST_SIZE = 0.20

def load_data(path):
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}. Place Titanic train.csv in data/ or set TITANIC_CSV.")
    data = pd.read_csv(path)
    required = [TARGET, *CORE_NUMERIC, *CORE_CATEGORICAL, EXTRA_FEATURE]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return data

def make_pipeline(numeric_features, categorical_features):
    numeric_pipeline = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())])
    categorical_pipeline = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("encoder", OneHotEncoder(handle_unknown="ignore"))])
    preprocessing = ColumnTransformer([("numeric", numeric_pipeline, numeric_features), ("categorical", categorical_pipeline, categorical_features)])
    return Pipeline([("preprocessing", preprocessing), ("classifier", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE))])

def evaluate_condition(name, features, X_train, X_test, y_train, y_test):
    numeric = [feature for feature in features if feature in CORE_NUMERIC or feature == EXTRA_FEATURE]
    categorical = [feature for feature in features if feature in CORE_CATEGORICAL]
    model = make_pipeline(numeric, categorical)
    model.fit(X_train[features], y_train)
    predictions = model.predict(X_test[features])
    return {"Condition": name, "Features": ", ".join(features), "Accuracy": accuracy_score(y_test, predictions), "Precision": precision_score(y_test, predictions, zero_division=0), "Recall": recall_score(y_test, predictions, zero_division=0), "F1": f1_score(y_test, predictions, zero_division=0)}

def main():
    data = load_data(CSV_PATH)[[TARGET, *CORE_NUMERIC, *CORE_CATEGORICAL, EXTRA_FEATURE]].dropna(subset=[TARGET]).copy()
    X, y = data.drop(columns=TARGET), data[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE)
    core = CORE_NUMERIC + CORE_CATEGORICAL
    results = [evaluate_condition("Control: core features", core, X_train, X_test, y_train, y_test), evaluate_condition("Experimental: core + Fare", core + [EXTRA_FEATURE], X_train, X_test, y_train, y_test)]
    print(f"Dataset: {CSV_PATH} | Rows: {len(data)} | Train: {len(X_train)} | Test: {len(X_test)}")
    print(pd.DataFrame(results).to_string(index=False, float_format=lambda value: f"{value:.4f}"))
    print("Interpretation: this single split is illustrative; do not infer general improvement or statistical significance.")

if __name__ == "__main__":
    main()
