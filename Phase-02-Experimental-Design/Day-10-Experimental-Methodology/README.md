# 🧪 Day 10: Experimental Methodology

## Introduction

After establishing baseline models, the next step is to plan an experiment that can answer a research question fairly and systematically.

**Experimental methodology** describes how an investigation is carried out: what is changed, what is held constant, how data is divided, how models are trained and evaluated, and how results are interpreted.

A model comparison can be misleading when multiple choices change at once or when evaluation data influences decisions being tested. A clear methodology helps isolate the question under investigation and makes evidence easier to assess.

## 🎯 Learning Objectives

By the end of this chapter, you should be able to:

- Translate a research question into an experimental plan.
- Identify independent, dependent, and controlled variables.
- Define a fair comparison between methods.
- Understand training, validation, and test data roles.
- Recognize confounding factors and data leakage.
- Use controlled experiments to evaluate feature or model changes.
- Record experimental decisions and limitations.

## 🧠 1. What Is Experimental Methodology?

Experimental methodology is the planned procedure for testing a research question.

For machine learning, it includes dataset and target selection, input features, data splitting, preprocessing, model configuration, training procedure, evaluation metrics, comparison method, and result reporting.

A good methodology helps ensure that observed differences relate to the change being investigated rather than unrelated differences in the experiment.

## 🔍 2. From Research Question to Experiment

A research question should lead to a testable comparison.

**Example research question:**

> Does adding a predefined passenger feature group change Logistic Regression performance on the Titanic survival task?

| Element | Definition |
|---|---|
| Objective | Evaluate whether adding a feature group changes predictive performance |
| Dataset | Titanic dataset from Day 8 |
| Target | Survived |
| Control condition | Logistic Regression with a predefined core feature set |
| Experimental condition | Same model with an additional feature |
| Independent variable | Feature-set condition |
| Dependent variables | Predefined metrics on held-out data |
| Controlled conditions | Split, target, model family, preprocessing protocol, metrics |
| Evidence | Metric comparison and documented limitations |

This is a proposed experiment, not a claim that the added feature improves performance.

## ⚖️ 3. Variables in an ML Experiment

### Independent Variable

The independent variable is the factor deliberately changed between experimental conditions.

Examples include model architecture, feature set, learning rate, data augmentation strategy, or training sample size.

### Dependent Variable

The dependent variable is the outcome measured to assess the change.

Examples include accuracy, F1-score, validation loss, training time, or calibration error.

Choose outcome measures before examining test results whenever possible.

### Controlled Variables

Controlled variables are conditions kept the same to support a fair comparison.

Examples include dataset version, train/test split, target definition, preprocessing protocol, evaluation metric, and training budget.

If several factors change simultaneously, it may be difficult to determine which change explains the result.

## 🧪 4. Control and Experimental Conditions

A controlled experiment compares a reference condition with a condition that includes the change being investigated.

| Component | Control | Experimental |
|---|---|---|
| Dataset | Same | Same |
| Train/test split | Same | Same |
| Model | Logistic Regression | Logistic Regression |
| Preprocessing | Same protocol | Same protocol |
| Features | Core features | Core + added feature |
| Metrics | Same | Same |

The feature set is the intended independent variable. If model, split, features, and preprocessing all change at once, the comparison does not isolate the feature effect.

## 🧩 5. Data Splits: Train, Validation, and Test

### Training Set
Used to fit model parameters and training-time preprocessing.

### Validation Set
Used during development to compare candidate configurations, tune hyperparameters, or make model-selection decisions.

### Test Set
Reserved for final evaluation of the selected approach. It should not guide repeated tuning or feature choices.

```text
Dataset
  ↓
Training Set ── Fit preprocessing and model parameters
  ↓
Validation Set ── Select configurations / tune choices
  ↓
Freeze experiment decisions
  ↓
Test Set ── Final evaluation
```

For smaller datasets, cross-validation can support model selection or performance estimation. The test set must remain separate from decisions made using validation results.

## 🚨 6. Data Leakage

Data leakage occurs when information that would not legitimately be available during training or prediction influences the model or evaluation.

Examples:
- Fitting preprocessing on the full dataset before splitting.
- Selecting features based on test-set performance.
- Using variables recorded after the target event.
- Tuning repeatedly against test results.
- Allowing related observations into both train and test sets when group separation is needed.

Prevent leakage by defining the prediction scenario, splitting appropriately, and fitting learned preprocessing only within training data or training folds.

## 🔗 7. Confounding and Fair Comparisons

A comparison is fair when experimental conditions differ in the intended factor while other relevant conditions remain fixed.

A confounding factor is an additional change that may influence the measured outcome and make the result difficult to attribute to the intended factor.

For example, comparing a baseline trained on one split with an experimental model trained on a different split may confound the feature effect with split variation.

## 🔁 8. Repeated Experiments and Random Seeds

A single split or random initialization may produce a result sensitive to chance.

A fixed random seed makes a run reproducible, but it does not show that the result is robust across different splits or seeds.

When appropriate, repeat the experiment across predefined seeds or use cross-validation. Report the number of runs and summarize variation rather than selecting only the best result.

Do not change the evaluation plan after seeing results simply to obtain a better score.

## 📝 9. Experimental Protocol Template

| Item | Record |
|---|---|
| Research question | What are you testing? |
| Hypothesis | What outcome do you expect and why? |
| Dataset/version | Which data are used? |
| Target | What is predicted? |
| Conditions | Control and experimental setups |
| Independent variable | What changes? |
| Dependent measures | What outcomes are measured? |
| Controlled variables | What remains constant? |
| Split strategy | How are train/validation/test data formed? |
| Preprocessing | Which transformations are fitted, and on what data? |
| Model and settings | Algorithm and configuration |
| Evaluation | Metrics and comparison procedure |
| Reproducibility | Seeds, package versions, and code location |
| Limitations | What could affect interpretation? |

## 🧪 10. Practical Exercise: Controlled Feature Comparison

Use the Titanic dataset and Day 9 Logistic Regression benchmark as the starting point.

**Research question:** Does adding a predefined feature to a core feature set change held-out classification performance?

Tasks:
1. Define a core feature set before model evaluation.
2. Define one additional feature group.
3. Use the same stratified train/test split for both conditions.
4. Build preprocessing pipelines that fit only on training data.
5. Use the same model family and settings.
6. Evaluate both conditions on the same held-out observations.
7. Compare accuracy, precision, recall, and F1-score.
8. Record the result and discuss limitations.

Do not use test performance to choose which features belong in the experimental group. This exercise demonstrates controlled comparison; it does not claim improvement.

## 🚫 Common Mistakes

1. Changing several factors at once and attributing the result to one change.
2. Choosing metrics only after seeing which ones look favorable.
3. Reusing test data for feature selection or hyperparameter tuning.
4. Comparing models evaluated on different splits.
5. Failing to document data versions or preprocessing.
6. Treating a fixed random seed as proof of robustness.
7. Reporting only the best run and omitting variation.
8. Making claims beyond the experiment's design.

## ✅ Key Takeaways

- Experimental methodology turns a research question into a testable procedure.
- Define the intended change and measured outcomes before running the experiment.
- Keep relevant conditions fixed for fair comparisons.
- Training, validation, and test data have distinct roles.
- Data leakage and confounding can invalidate comparisons.
- Repeated runs or cross-validation can reveal sensitivity to split variation.
- Document decisions, settings, and limitations so the experiment can be checked.

## 📚 References & Further Reading

1. [Scikit-learn — Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html)
2. [Scikit-learn — Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
3. [Scikit-learn — Pipeline and composite estimators](https://scikit-learn.org/stable/modules/compose.html)
4. [Google — Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml)

## 🚀 Continue the Journey

**Previous:** [Day 9 — Baseline Models](../Day-09-Baseline-Models/README.md)

**Next:** Day 11 — Reproducibility (coming soon)

Practical implementation:
- [Python experimental methodology script](day_10_experimental_methodology.py)
- [Day 10 Jupyter / Kaggle notebook](Day-10-Experimental-Methodology.ipynb)

⭐ Plan carefully. Control comparisons. Draw conclusions from evidence.
