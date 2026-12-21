# 📊 Day 9: Baseline Models

## Introduction

After selecting and assessing a dataset, the next step is to establish a reference point for model performance.

**A baseline model** is a simple, clearly defined method used to evaluate whether a more involved model, feature set, or experimental approach provides meaningful improvement.

A model's score is difficult to interpret in isolation. A result becomes more informative when compared against a reasonable baseline under the same evaluation conditions.

In this chapter, we'll learn what baselines are, why they matter in machine learning research, and how to compare simple classification approaches fairly.

**Research Question → Dataset → Baseline → Experimental Comparison → Interpretation**

---

## 🎯 Learning Objectives

By the end of this chapter, you should be able to:

- Explain the role of baseline models in ML research.
- Distinguish simple rule-based baselines from learned models.
- Establish a basic baseline for a classification task.
- Compare models using the same data split and evaluation metrics.
- Understand why preprocessing must be fitted using training data only.
- Interpret accuracy, precision, recall, F1-score, and a confusion matrix.
- Recognize limitations of a single holdout evaluation.
- Document a baseline experiment so that future comparisons are fair and reproducible.

---

## 🧠 1. What Is a Baseline Model?

A baseline is a reference method that gives us a starting point for comparison.

Suppose a research project proposes a new model architecture or feature-selection technique. Before claiming that the proposed approach is better, the researcher should compare it with a simpler method.

A baseline helps answer:

- Is the proposed approach better than a simple strategy?
- Does the added complexity provide a measurable benefit?
- Is the evaluation procedure working as expected?
- Are the reported results meaningful relative to a reference?

A baseline does not need to be sophisticated. Its value comes from being understandable, appropriate, and evaluated fairly.

---

## 🔍 2. Types of Baselines

Different tasks require different baseline strategies.

### A. Simple Rule-Based Baseline

A rule-based baseline uses a transparent rule instead of learning a complex relationship from the data.

For a binary classification problem, a simple rule might always predict the most frequent class in the training data.

This can be useful when classes are unevenly distributed. It tells us how well a model might appear to perform by exploiting the dominant class alone.

### B. Dummy Classifier

A dummy classifier is a model that follows a simple prediction strategy without learning meaningful relationships between input features and the target.

Common strategies include:

| Strategy | Description |
|---|---|
| Most frequent | Always predicts the most common class in the training labels |
| Prior | Predicts according to the class distribution observed during training |
| Stratified | Randomly predicts according to the training class distribution |
| Uniform | Predicts classes with equal probability |

The correct strategy depends on the task and the purpose of the baseline.

A dummy classifier is a sanity check. It is not necessarily a sufficient scientific benchmark by itself.

### C. Simple Learned Model

A simple learned model uses the training data to learn a relationship between features and the target.

Examples include:

- Logistic Regression for classification.
- Linear Regression for regression.
- A shallow Decision Tree.
- Naive Bayes for suitable classification tasks.

A simple learned model can provide a stronger reference than a dummy classifier while remaining relatively easy to understand.

---

## 🎯 3. Why Baselines Matter in Research

Consider a hypothetical experiment comparing a new classification method with a simple reference model.

| Model | Test Accuracy |
|---|---:|
| Majority-class baseline | 70% |
| Proposed model | 82% |

The proposed model has a higher accuracy in this illustrative comparison. However, accuracy alone does not establish that the improvement is reliable or meaningful.

Researchers should also ask:

- Were both models evaluated on the same test observations?
- Was the test set kept separate from training and model selection?
- Were the same target labels used?
- Was preprocessing handled consistently?
- Are other metrics important for this task?
- Could the result vary under another data split?

The numbers above are illustrative only. They are not results from the Titanic dataset or this repository's experiment.

---

## ⚖️ 4. Designing a Fair Baseline Comparison

A baseline comparison should be designed so that differences in evaluation conditions do not unfairly favor one model.

### Important principles

| Principle | Why it matters |
|---|---|
| Same dataset | Models should be evaluated on the same task and observations |
| Same target | Each model must predict the same outcome |
| Same test set | Results should be directly comparable |
| Training-only preprocessing | Prevents test information from influencing model fitting |
| Appropriate features | Inputs should be available at the intended prediction time |
| Consistent metrics | Enables meaningful comparison |
| Documented random seed | Makes the split easier to reproduce |
| Clear limitations | Prevents overclaiming from a single experiment |

### A basic workflow

```text
Load and Inspect Dataset
          ↓
Select Prediction Features and Target
          ↓
Split into Training and Test Sets
          ↓
Fit Baseline on Training Data
          ↓
Fit Simple Learned Model on Training Data
          ↓
Predict on the Same Test Set
          ↓
Calculate Metrics
          ↓
Compare and Interpret Results
```

The test set should not be used to choose features, fit transformations, or tune model settings.

---

## 🧹 5. Preprocessing and Data Leakage

Many datasets contain missing values or categorical variables that models cannot use directly.

Common preprocessing steps include:

- Imputing missing numerical values.
- Imputing missing categorical values.
- Encoding categorical features.
- Scaling numerical features when required by the model.

These steps can introduce data leakage if fitted on the full dataset before splitting.

### Incorrect approach

1. Calculate imputation values using all observations.
2. Encode or scale the entire dataset.
3. Split the transformed data into train and test sets.
4. Evaluate the model.

The test set has already influenced preprocessing.

### Safer approach

1. Split the dataset into train and test sets.
2. Fit preprocessing transformations on training data.
3. Transform the training data.
4. Apply the fitted transformations to test data.
5. Fit the model on training data.
6. Evaluate on the test set.

A scikit-learn **Pipeline** helps keep preprocessing and model fitting together so that transformations are fitted correctly.

---

## 📏 6. Evaluation Metrics for Classification

A baseline comparison should use metrics appropriate to the task.

For this chapter, we will use the Titanic survival classification task, where the target is:

- 0 — Did not survive
- 1 — Survived

### Accuracy

Accuracy is the proportion of predictions that are correct.

[
Accuracy = \frac{TP + TN}{TP + TN + FP + FN}
]

Accuracy can be misleading when classes are imbalanced or when different types of errors have different importance.

### Precision

Precision measures how many predicted positive cases were actually positive.

[
Precision = \frac{TP}{TP + FP}
]

A higher precision means fewer false positive predictions among the cases predicted as positive.

### Recall

Recall measures how many actual positive cases were correctly identified.

[
Recall = \frac{TP}{TP + FN}
]

A higher recall means fewer actual positive cases were missed.

### F1-Score

F1-score is the harmonic mean of precision and recall.

[
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
]

It combines precision and recall into a single measure. It should not replace examining the individual metrics when their trade-off matters.

### Confusion Matrix

A confusion matrix summarizes the relationship between actual and predicted classes.

| | Predicted 0 | Predicted 1 |
|---|---:|---:|
| Actual 0 | True Negative (TN) | False Positive (FP) |
| Actual 1 | False Negative (FN) | True Positive (TP) |

It helps identify the types of classification errors that a single score may hide.

---

## 🧪 7. Worked Example: Titanic Survival Prediction

We will continue with the Titanic dataset assessed in Day 8.

### Research Question

> How do a majority-class baseline and logistic regression compare when evaluated on the same held-out data?

### Baseline 1: Majority-Class Dummy Classifier

The classifier predicts the most frequent target class in the training data for every test observation.

This gives us a simple reference point that does not use passenger features to distinguish individual cases.

### Baseline 2: Logistic Regression

Logistic Regression is a simple learned classification model. It estimates a relationship between input features and the probability of a class.

For this exercise, candidate features include:

- Pclass
- Sex
- Age
- SibSp
- Parch
- Fare
- Embarked

The available columns are checked in the implementation. Features such as Boat or Body are excluded because they may reveal outcome information rather than represent valid prediction-time inputs.

### Experiment Setup

| Item | Approach |
|---|---|
| Dataset | Titanic dataset from Day 8 |
| Target | Survived |
| Split | Stratified 80% training / 20% test |
| Random seed | 42 |
| Baseline | Majority-class Dummy Classifier |
| Learned model | Logistic Regression |
| Preprocessing | Median imputation and scaling for numerical features; most-frequent imputation and one-hot encoding for categorical features |
| Evaluation | Accuracy, precision, recall, F1-score, confusion matrix |

Both models are evaluated on the same test set. Preprocessing for Logistic Regression is fitted only on training data through a pipeline.

This is a single holdout experiment. It does not establish the final expected performance of either model.

---

## 📊 8. Interpreting the Results

After running the script or notebook, compare the model metrics.

| Question | What to examine |
|---|---|
| Which model has higher accuracy? | Overall proportion of correct predictions |
| Does Logistic Regression identify more positive cases? | Recall |
| Are positive predictions more reliable? | Precision |
| Is there a balance between precision and recall? | F1-score |
| What types of errors occur? | Confusion matrix |
| Is the comparison fair? | Same test observations, target, and metric definitions |
| Is the result conclusive? | Consider the single split and experiment limitations |

Do not claim that one model is generally superior based on one dataset and one holdout split.

A baseline comparison is an initial reference. More robust estimation and experimental controls will be covered in later chapters.

---

## 🚨 9. Common Baseline Experiment Mistakes

1. **Using no baseline:** Reporting a model score without a reference makes improvement difficult to judge.
2. **Choosing an unreasonable baseline:** A baseline should be appropriate to the task, not selected just to make the proposed model look better.
3. **Comparing different test sets:** Results become harder to interpret if models are evaluated on different observations.
4. **Fitting preprocessing on all data:** This can leak information from the test set into training.
5. **Using target-revealing features:** A high score may reflect leakage instead of valid prediction.
6. **Reporting accuracy alone:** It may hide poor performance on one class.
7. **Treating one split as definitive:** A single holdout result may vary with the split.
8. **Overclaiming improvement:** A higher score in one experiment does not establish broad generalization or statistical significance.

---

## 🧠 10. Baseline Experiment Checklist

Before reporting a comparison, check:

- [ ] Research question and target are clearly defined.
- [ ] Baseline strategy is appropriate and explained.
- [ ] A simple learned model is included where useful.
- [ ] Both models use the same dataset and target.
- [ ] Train/test split is documented.
- [ ] Random seed is recorded.
- [ ] Features are defensible for the prediction scenario.
- [ ] Preprocessing is fitted on training data only.
- [ ] Both models are evaluated on the same test set.
- [ ] Suitable metrics are reported.
- [ ] Confusion matrices are examined.
- [ ] Results are interpreted without unsupported claims.
- [ ] Limitations are documented.

---

## 🧪 11. Practical Exercise

Using the Titanic dataset, establish and compare the two baseline approaches.

### Tasks

1. Load the dataset and confirm the target column.
2. Select input features that are appropriate for prediction.
3. Create a stratified train/test split.
4. Fit a majority-class Dummy Classifier.
5. Build a preprocessing pipeline for Logistic Regression.
6. Fit the pipeline on training data.
7. Generate predictions for the same test set.
8. Calculate accuracy, precision, recall, and F1-score.
9. Display confusion matrices and a comparison table.
10. Write a short interpretation of the results and limitations.

### Deliverable

A reproducible baseline experiment with code, metrics, model comparison, and a brief evidence-based interpretation.

Do not claim that feature selection improves performance in this chapter. That requires a separate experiment with controlled conditions.

---

## 💡 Researcher's Mindset

**A baseline is not just a simple model. It is the reference that makes a model comparison meaningful.**

Before claiming that a method improves performance, ask:

- What is it being compared against?
- Was the comparison fair?
- Is the difference meaningful for the task?
- What evidence supports the conclusion?

---

## ✅ Key Takeaways

- A baseline provides a reference point for model performance.
- Dummy classifiers offer simple sanity-check baselines.
- Simple learned models such as Logistic Regression provide useful benchmarks.
- Comparisons should use the same target, test observations, and metrics.
- Preprocessing must be fitted using training data only.
- Accuracy should be interpreted alongside precision, recall, F1-score, and confusion matrix.
- A single holdout result has limitations and should not be overgeneralized.
- Research claims must be supported by the experimental evidence.

---

## 📚 References & Further Reading

1. [Scikit-learn — Dummy estimators](https://scikit-learn.org/stable/api/sklearn.dummy.html)
2. [Scikit-learn — Logistic Regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)
3. [Scikit-learn — Pipeline and composite estimators](https://scikit-learn.org/stable/modules/compose.html)
4. [Scikit-learn — Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
5. [Scikit-learn — Model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)

---

## 🚀 Continue the Journey

### ⏭️ Next: Day 10 — Experimental Methodology

After establishing baseline models, we'll learn how to plan comparisons, control experimental variables, and design a method that can test a research question fairly.

**Previous:** [Day 8 — Dataset Selection](../Day-08-Dataset-Selection/README.md)

**Next:** Day 10 — Experimental Methodology (coming soon)

---

⭐ Learn carefully. Compare fairly. Draw conclusions from evidence.

## Practical Implementation

- [Python baseline models script](day_9_baseline_models.py)
- [Day 9 Jupyter / Kaggle notebook](Day-09-Baseline-Models.ipynb)

The notebook is provided for hands-on use in Kaggle. Its cells have not been executed or verified against the attached Kaggle dataset yet.
