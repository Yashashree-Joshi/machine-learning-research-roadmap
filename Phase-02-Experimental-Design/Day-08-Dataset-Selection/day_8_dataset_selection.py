# -*- coding: utf-8 -*-
"""day-8-dataset-selection.py

Machine Learning Research Roadmap
Day 8: Dataset Selection

This script performs an initial assessment of the Titanic training dataset.
It inspects the data before model development; it does not train a model.

Dataset:
https://www.kaggle.com/datasets/yashashree01/titanic-dataset-for-ml-research-roadmap
"""

# ============================================================
# 📊 Day 8: Dataset Selection
# ============================================================

"""# 🧠 Machine Learning Research Roadmap

## Day 8: Dataset Selection

> Before training a model, understand whether the data can support the research question.

In this chapter, we'll assess a dataset before building any model.

Our research question for this exercise is:

**Does feature selection improve Titanic survival prediction performance?**

We will inspect the dataset's structure, features, target, missing values,
duplicates, class distribution, and columns that need further investigation.

This is a dataset assessment exercise. We will not train a model or report
any model performance results.
"""

# ============================================================
# 1. Import the required library
# ============================================================

"""Pandas helps us load and inspect tabular data.
Path provides a convenient way to define and check the dataset location.
"""

import pandas as pd
from pathlib import Path

# ============================================================
# 2. Load the dataset
# ============================================================

"""The Titanic dataset was used in earlier chapters of this roadmap.

The path below follows the Kaggle input path used in the Day 2 notebook.
If the dataset is attached under a different location in your Kaggle
notebook, update DATA_PATH before running the script.
"""

DATA_PATH = Path(
    "/kaggle/input/datasets/yashashree01/"
    "titanic-dataset-for-ml-research-roadmap/train.csv"
)

if not DATA_PATH.exists():
    raise FileNotFoundError(
        "Could not find train.csv at the configured path. "
        "Check that the Titanic dataset is attached to your Kaggle notebook "
        "and update DATA_PATH if its location is different."
    )

train = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully.")
print("Dataset shape:", train.shape)

# ============================================================
# 3. Understand the dataset structure
# ============================================================

"""The shape tells us the number of observations and columns.

Rows represent observations. Columns represent variables, which may
include input features, identifiers, and the target variable.
"""

print("\nFirst five rows:")
print(train.head().to_string(index=False))

print("\nDataset information:")
train.info()

print("\nNumerical summary:")
print(train.describe().to_string())

print("\nColumn names:")
print(train.columns.tolist())

# ============================================================
# 4. Identify the target variable
# ============================================================

"""For this exercise, the target variable is Survived.

We check that the expected column exists before inspecting it.
"""

TARGET_COLUMN = "Survived"

if TARGET_COLUMN not in train.columns:
    raise KeyError(
        f"Expected target column '{TARGET_COLUMN}' was not found. "
        "Inspect the available columns and update TARGET_COLUMN if needed."
    )

print("Target column:", TARGET_COLUMN)
print("Target data type:", train[TARGET_COLUMN].dtype)
print("Unique target values:", train[TARGET_COLUMN].dropna().unique())

# ============================================================
# 5. Identify numerical and categorical columns
# ============================================================

"""Understanding feature types helps us plan suitable preprocessing later.

This is a basic data-type inspection. A numerical column is not
automatically a continuous measurement. For example, Pclass is stored
as a number but represents passenger class.
"""

numerical_columns = train.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_columns = train.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

print("Numerical columns:")
print(numerical_columns)

print("\nCategorical columns:")
print(categorical_columns)

print("\nTarget column:", TARGET_COLUMN)

# ============================================================
# 6. Inspect missing values
# ============================================================

"""Missing values can affect which observations and features are usable.

We calculate the missing-value count and percentage for each column.
We will not automatically drop or impute any feature in this chapter.
Those decisions require further investigation and documentation.
"""

missing_summary = pd.DataFrame({
    "Missing Values": train.isnull().sum(),
    "Missing Percentage": (train.isnull().mean() * 100).round(2)
})

missing_summary = missing_summary.sort_values(
    by="Missing Values",
    ascending=False
)

print("Missing-value summary:")
print(missing_summary.to_string())

# ============================================================
# 7. Check duplicate records
# ============================================================

"""Exact duplicate rows may indicate repeated records.

A duplicate row is not automatically invalid in every dataset. We need
to understand the unit of observation and collection process before
deciding how duplicates should be handled.
"""

duplicate_count = train.duplicated().sum()

print("Number of exact duplicate rows:", duplicate_count)

# ============================================================
# 8. Inspect target class distribution
# ============================================================

"""Class distribution helps us understand whether one target class is
represented much more frequently than another.

We inspect both counts and percentages. We do not assume that the
dataset is balanced or imbalanced before seeing the output.
"""

target_counts = train[TARGET_COLUMN].value_counts(dropna=False)

target_percentages = (
    train[TARGET_COLUMN]
    .value_counts(normalize=True, dropna=False)
    .mul(100)
    .round(2)
)

target_distribution = pd.DataFrame({
    "Count": target_counts,
    "Percentage": target_percentages
})

print("Target class distribution:")
print(target_distribution.to_string())

# ============================================================
# 9. Review possible identifiers and leakage columns
# ============================================================

"""A feature should only be used if it is appropriate for the intended
prediction scenario.

PassengerId is an identifier rather than an ordinary passenger
characteristic. Name and Ticket may require careful treatment.
Cabin may contain substantial missingness in this dataset version.
Boat and Body may reveal information about the survival outcome.

These columns are prompts for investigation, not automatic instructions
to remove them. Consider what information would be available at the
actual prediction time.
"""

columns_to_review = [
    "PassengerId",
    "Name",
    "Ticket",
    "Cabin",
    "Boat",
    "Body",
]

present_review_columns = [
    column for column in columns_to_review if column in train.columns
]

print("Columns that need additional review:")
print(present_review_columns)

print(
    "\nReview these columns for identifier effects, missingness, "
    "prediction-time availability, and possible target leakage."
)

# ============================================================
# 10. Create a dataset assessment summary
# ============================================================

"""This summary collects basic facts from the inspection above.

It does not automatically decide whether the dataset is suitable.
That conclusion depends on the research question, intended prediction
scenario, and evidence gathered during the assessment.
"""

assessment_summary = {
    "Number of observations": train.shape[0],
    "Number of columns": train.shape[1],
    "Target column": TARGET_COLUMN,
    "Total missing values": int(train.isnull().sum().sum()),
    "Exact duplicate rows": int(duplicate_count),
    "Numerical columns": len(numerical_columns),
    "Categorical columns": len(categorical_columns),
}

print("Dataset assessment summary:")
for item, value in assessment_summary.items():
    print(f"{item}: {value}")

# ============================================================
# 11. Researcher's assessment
# ============================================================

"""Use the outputs from this script to answer the questions below.

1. Does the dataset contain the target needed for the research question?
2. Are there candidate input features to investigate for feature selection?
3. Which columns contain missing values?
4. What does the target class distribution look like?
5. Which columns need further review before model development?
6. What limitations should be documented?

Do not write conclusions that are not supported by the outputs.
Do not claim that feature selection improves performance: no model
comparison has been conducted in this chapter.
"""

# ============================================================
# ✅ Conclusion
# ============================================================

"""In this chapter, we assessed the Titanic dataset before model training.

We inspected:
- Dataset dimensions and structure
- Target variable
- Numerical and categorical columns
- Missing values
- Duplicate rows
- Target class distribution
- Columns that require further review

The next step in the roadmap is to understand baseline models. A baseline
will provide a reference point for future experimental comparisons.

Remember:

Dataset → Model → Score is not enough.

Research requires us to understand and justify the data before drawing
conclusions from an experiment.
"""

print("\nDay 8 dataset assessment completed.")
