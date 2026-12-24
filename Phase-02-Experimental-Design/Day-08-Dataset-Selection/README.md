# 📊 Day 8: Dataset Selection

## Introduction

A research question and hypothesis give a machine learning study direction. But before building a model, we need to decide what data can be used to investigate that question.

**Dataset selection** is the process of identifying and evaluating data that is appropriate for a research objective.

A dataset is not automatically suitable because it is popular, large, or easy to download. It needs to align with the research question, contain relevant information, have understandable labels and provenance, and support a valid evaluation.

In this chapter, we'll learn to assess a dataset before using it in an experiment.

**Research Question → Dataset Requirements → Dataset Selection → Dataset Assessment → Experimental Design**

---

## 🎯 Learning Objectives

By the end of this chapter, you should be able to:

- Explain why dataset selection is part of experimental design.
- Translate a research question into dataset requirements.
- Evaluate dataset size, features, target labels, and data quality.
- Inspect class distribution and identify potential imbalance.
- Recognize common data leakage risks.
- Assess documentation, access, licensing, and reproducibility.
- Create a structured dataset assessment.

---

## 🧠 1. Why Dataset Selection Matters

The dataset determines what a model can learn and what a researcher can reasonably conclude.

A dataset that does not represent the research problem can lead to misleading conclusions. A dataset with noisy labels, missing information, unsuitable features, or leakage can also compromise an experiment.

Consider the research question:

> Does feature selection improve classification performance?

To investigate it, we need a dataset with a classification target and a meaningful set of input features. We also need a plan to compare feature-selection and no-feature-selection conditions fairly.

Dataset selection is not just downloading data. It is deciding whether the data can support the investigation.

---

## 🔗 2. Connecting the Research Question to Dataset Requirements

Start with the research question and identify what the dataset must contain.

| Research question | Dataset requirements |
|---|---|
| Can features predict a category? | Features and a defined categorical target |
| Does feature selection improve performance? | Sufficient candidate features, a target, and a consistent comparison protocol |
| Can a model generalize to another population? | Data from meaningfully different populations or settings |
| Can images be classified? | Images and usable labels |
| Can speech patterns be classified? | Audio or valid speech-derived features and labels |

### 📝 Translate a Question Into Requirements

Example question:

> Does feature selection improve classification performance on the Titanic dataset?

Requirements:

- A classification target.
- Multiple candidate input features.
- Enough observations to support a repeatable evaluation.
- Features whose availability at prediction time is defensible.
- A consistent train/test or cross-validation strategy.
- A dataset source and description that can be documented.

---

## 📂 3. Dataset Size and Structure

Dataset size is often described using the number of samples and features.

- **Samples / observations / records:** individual data points.
- **Features / predictors / input variables:** information used by the model.
- **Target / label:** outcome the supervised model is intended to predict.

A dataset with many rows is not automatically better. Suitability depends on the task, data quality, representativeness, complexity, and evaluation requirements.

### Dataset size considerations

| Dataset characteristic | Questions to ask |
|---|---|
| Number of samples | Is the sample size appropriate for this experiment? |
| Number of features | Are features relevant and understood? |
| Number of classes | What categories must the model distinguish? |
| Data granularity | Is each row a person, event, image, time point, or something else? |
| Sampling | How were observations collected? |

There is no universal minimum sample size for machine learning. Requirements vary by task and study design.

---

## 🧹 4. Data Quality

Before modeling, inspect the dataset for issues that could affect the experiment.

### Common data quality concerns

- Missing values
- Duplicate records
- Incorrect or inconsistent labels
- Inconsistent data formats
- Invalid values
- Outliers
- Data collected under inconsistent conditions

### Example

| Age |
|---:|
| 22 |
| 24 |
| 31 |
| -450 |

The value -450 may indicate an error, but an unusual value should not be removed automatically. Investigate its origin and decide how to handle it using a documented process.

### Questions to ask

- Are missing values present?
- Are duplicate rows or entities present?
- Are labels consistent?
- Are feature units and formats consistent?
- Are suspicious values possible or erroneous?
- What preprocessing might be required?

---

## 🏷️ 5. Target Labels and Feature Types

For supervised learning, the dataset must include a target variable with labels that correspond to the task.

| Feature / target | Example |
|---|---|
| Numerical feature | Age, Fare, Temperature |
| Categorical feature | Passenger class, Country |
| Binary target | Survived / Not survived |
| Multiclass target | Class A / Class B / Class C |
| Continuous target | House price |

Understand what every feature represents, how it was measured, and whether it would be available when the model is used.

---

## ⚖️ 6. Class Distribution and Imbalance

Class imbalance occurs when classes have substantially different numbers of observations.

Illustrative binary classification dataset:

| Class | Samples | Proportion |
|---|---:|---:|
| Class A | 900 | 90% |
| Class B | 100 | 10% |
| Total | 1,000 | 100% |

In this example, a classifier that always predicts Class A would achieve 90% accuracy, but it would fail to identify Class B.

This is why accuracy alone may not provide a complete picture.

Depending on the problem, researchers may inspect:

- Precision
- Recall
- F1-score
- Balanced accuracy
- Confusion matrix
- ROC-AUC or PR-AUC, where appropriate

Class imbalance does not automatically mean that the dataset is unusable. It needs to be understood and addressed as part of the experimental design.

---

## 🚨 7. Data Leakage

**Data leakage** occurs when information that would not legitimately be available to the model at the time of prediction influences training or evaluation.

Leakage can make a model appear more effective than it actually is.

### Target leakage

A feature contains information that directly or indirectly reveals the target.

Illustrative Titanic prediction features:

| Feature | Consideration |
|---|---|
| Age | Potentially useful input |
| Fare | Potentially useful input |
| Passenger class | Potentially useful input |
| Lifeboat assignment | May reveal survival information |
| Body identification | May reveal the outcome |

The suitability of a feature depends on the prediction scenario. The researcher should consider what information is available at the actual prediction time.

### Train-test leakage

Test data influences model development. Leakage can occur when researchers:

- Fit preprocessing transformations on the entire dataset before splitting.
- Perform feature selection using the full dataset.
- Tune model parameters using the test set.
- Allow related or duplicate observations to appear across train and test sets.
- Split grouped or time-dependent data in a way that violates the real-world scenario.

### Preventing leakage

- Split data before fitting learned preprocessing steps.
- Fit transformations on training data only.
- Use pipelines where appropriate.
- Keep the test set separate from model selection.
- Use group-aware or time-aware splits when the data structure requires them.

---

## 📚 8. Dataset Documentation and Provenance

A dataset should be traceable and understandable.

Record:

- Dataset name and source.
- URL or access method.
- Dataset version or access date, when available.
- Collection process.
- Description of features and labels.
- Population and sampling method.
- Known limitations.
- License and terms of use.
- Any preprocessing performed.

Documentation supports transparency and reproducibility.

---

## ⚖️ 9. License, Ethics, and Privacy

Before using a dataset, check whether its use is permitted and appropriate.

Questions include:

- Does the dataset have a license?
- Are there restrictions on research, redistribution, or commercial use?
- Does it contain personal or sensitive information?
- Was the data collected with appropriate consent or authorization?
- Could the dataset or model create risks for individuals or groups?
- Are demographic groups underrepresented?
- Does the research need an ethics review?

Publicly accessible data is not necessarily unrestricted data.

---

## 🧪 10. Dataset Selection Checklist

Use this checklist before beginning model development:

- [ ] Dataset is relevant to the research question.
- [ ] Dataset source is recorded.
- [ ] Number of samples and features is known.
- [ ] Features and target are understood.
- [ ] Feature types have been identified.
- [ ] Missing values have been inspected.
- [ ] Duplicate observations have been checked.
- [ ] Label quality has been considered.
- [ ] Class distribution has been inspected.
- [ ] Potential leakage risks have been identified.
- [ ] Sampling and population limitations are understood.
- [ ] License and usage restrictions have been reviewed.
- [ ] Privacy and ethical considerations have been considered.
- [ ] The dataset supports a defensible evaluation strategy.

---

## 🔬 11. Worked Example: Assessing the Titanic Dataset

We will use the Titanic dataset as an illustrative assessment exercise.

Research question:

> Does feature selection improve classification performance on a classification task using the Titanic dataset?

Before training models, we will assess the dataset:

| Assessment item | What we need to inspect |
|---|---|
| Source | Dataset / competition source |
| Rows | Number of observations |
| Columns | Number of variables |
| Target | Survival label |
| Feature types | Numeric, categorical, etc. |
| Missing values | Counts and locations |
| Duplicate records | Potential duplicates |
| Class distribution | Survival classes |
| Leakage risks | Features that reveal outcome or are unavailable at prediction time |
| Suitability | Whether the data supports the proposed comparison |

This is an assessment plan. The actual values and findings should be obtained by running the code against the dataset, not guessed in advance.

---

## 🧠 12. Practical Exercise

Using the Titanic dataset, create a dataset assessment report.

### Tasks

1. Load the dataset.
2. Inspect its dimensions.
3. List the column names.
4. Identify the target variable.
5. Identify numerical and categorical features.
6. Calculate missing values per column.
7. Check duplicate rows.
8. Inspect the target class distribution.
9. Identify possible leakage or unsuitable features.
10. Write a short conclusion about whether the dataset is suitable for the proposed experiment and what limitations should be considered.

### Deliverable

A concise dataset assessment report with observations supported by your notebook outputs.

Do not train a model yet. This chapter is about deciding whether and how the data can support the experiment.

---

## 💡 Common Dataset Selection Mistakes

1. **Choosing data before defining the research question:** Data availability should not dictate an unrelated research question.
2. **Assuming bigger is always better:** Size alone does not establish data quality or relevance.
3. **Ignoring missing data:** Missingness may affect the sample or introduce bias.
4. **Ignoring class imbalance:** Accuracy may hide poor performance on minority classes.
5. **Overlooking leakage:** Leaked information can invalidate evaluation.
6. **Ignoring provenance:** Unclear sources make results difficult to interpret.
7. **Ignoring license and privacy:** Access does not automatically mean unrestricted use.
8. **Assuming the dataset represents everyone:** Sampling and population limits affect generalization.

---

## ✅ Key Takeaways

- Dataset selection should be driven by the research question.
- Dataset size, quality, features, labels, and structure matter.
- Class distribution should be inspected.
- Leakage can invalidate an evaluation.
- Dataset provenance, licensing, privacy, and ethics should be considered.
- Dataset assessment should happen before model training.

### 🧠 Researcher's Mindset

**Before asking what a model can learn, ask whether the data is capable of supporting the question you want to investigate.**

---

## 📚 References & Further Reading

1. [Kaggle — Getting Started on Kaggle Notebooks](https://www.kaggle.com/docs/notebooks)
2. [Scikit-learn — Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
3. [Scikit-learn — Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)
4. [Scikit-learn — Dataset loading utilities](https://scikit-learn.org/stable/datasets.html)

---

## 🚀 Continue the Journey

### ⏭️ Next: Day 9 — Baselines

After assessing the data, we'll learn why a research experiment needs baseline methods and how to establish a fair reference for comparison.

**Previous:** [Day 7 — Identifying Research Gaps](../../Phase-01-Research-Foundations/Day-07-Identifying-Research-Gaps/README.md)

**Next:** [Day 9 — Baseline Models](../Day-09-Baseline-Models/README.md)

---

⭐ Keep reading. Keep questioning. Keep researching.


## Practical Implementation

- [Python dataset assessment script](day_8_dataset_selection.py)
- [Day 8 Jupyter / Kaggle notebook](Day-08-Dataset-Selection.ipynb)

The notebook is provided for hands-on use in Kaggle. Its cells have not been executed or verified against the attached Kaggle dataset yet.
