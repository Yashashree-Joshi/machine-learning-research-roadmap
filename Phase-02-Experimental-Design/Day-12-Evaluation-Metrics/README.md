# Day 12 — Evaluation Metrics in Machine Learning

> Phase 2 — Experimental Design | Machine Learning Research Roadmap

## Introduction

A model does not have one universally meaningful score. Evaluation metrics describe different aspects of predictive performance, and the metric that matters depends on the task, class distribution, error costs, and research question.

A classifier can achieve high accuracy while missing many examples of a minority class. Another model can identify most positive cases but produce many false alarms. A researcher must understand what each metric measures before deciding whether a model is useful.

In this chapter, we will evaluate the Titanic survival classification baseline from earlier chapters. The goal is not to chase a high score. It is to learn how to calculate, select, compare, and interpret metrics without hiding important errors.

## Learning objectives

By the end of this chapter, you should be able to:

- Explain the confusion matrix and its four outcomes.
- Calculate accuracy, precision, recall, specificity, and F1-score.
- Explain balanced accuracy and why it can help with imbalanced classes.
- Interpret ROC curves, ROC-AUC, precision-recall curves, and average precision.
- Distinguish threshold-dependent from threshold-independent evaluation.
- Understand macro, micro, and weighted averaging for multiclass metrics.
- Select metrics based on the research objective and error costs.
- Identify common evaluation mistakes and report limitations responsibly.

## 1. Start with the prediction task

Before selecting a metric, define:

1. **What is the target?** The outcome the model predicts.
2. **Which class is positive?** For binary classification, explicitly define the event of interest.
3. **What counts as an error?** False positives and false negatives may have different consequences.
4. **What is the class distribution?** A dominant class can make accuracy misleading.
5. **How will predictions be used?** Ranking, screening, alerts, and final decisions may require different metrics.

For the Titanic example, the target is `Survived`: class 1 means survived and class 0 means did not survive. We will treat class 1 as the positive class.

## 2. Confusion matrix

A confusion matrix compares actual labels with predicted labels.

| | Predicted negative (0) | Predicted positive (1) |
|---|---:|---:|
| **Actual negative (0)** | True Negative (TN) | False Positive (FP) |
| **Actual positive (1)** | False Negative (FN) | True Positive (TP) |

- **True positive:** a positive case correctly predicted as positive.
- **True negative:** a negative case correctly predicted as negative.
- **False positive:** a negative case incorrectly predicted as positive.
- **False negative:** a positive case incorrectly predicted as negative.

Always check the class order and axis labels when reading a confusion matrix. A matrix without clear labels can be misinterpreted.

## 3. Core classification metrics

Let (TP), (TN), (FP), and (FN) denote the confusion-matrix counts.

### 3.1 Accuracy

[
Accuracy = rac{TP + TN}{TP + TN + FP + FN}
]

Accuracy is the fraction of all predictions that are correct. It is intuitive, but can hide poor minority-class performance when classes are imbalanced.

### 3.2 Precision (positive predictive value)

[
Precision = rac{TP}{TP + FP}
]

Precision answers: among the cases predicted positive, what fraction are actually positive? It is especially relevant when false positive predictions are costly.

If no cases are predicted positive, the denominator is zero. Software libraries define a configurable zero-division behavior; report the convention used.

### 3.3 Recall (sensitivity / true positive rate)

[
Recall = rac{TP}{TP + FN}
]

Recall answers: among all actual positive cases, what fraction did the model identify? It matters when missing positive cases is costly.

### 3.4 Specificity (true negative rate)

[
Specificity = rac{TN}{TN + FP}
]

Specificity measures how well the classifier identifies negative cases. It complements recall, which focuses on positive cases.

### 3.5 F1-score

[
F1 = 2 	imes rac{Precision 	imes Recall}{Precision + Recall}
]

F1 is the harmonic mean of precision and recall. It does not include true negatives directly, and it does not express the relative cost of false positives versus false negatives. Do not treat it as universally best.

### 3.6 Balanced accuracy

For binary classification:

[
Balanced Accuracy = rac{Sensitivity + Specificity}{2}
]

Balanced accuracy gives equal weight to recall for each class. It can be more informative than ordinary accuracy when class frequencies differ, but it still does not encode application-specific error costs.

## 4. A small numerical example

Suppose a test set contains the following hypothetical outcomes:

| | Predicted 0 | Predicted 1 |
|---|---:|---:|
| Actual 0 | 80 | 20 |
| Actual 1 | 10 | 40 |

Then (TN=80), (FP=20), (FN=10), and (TP=40).

- Accuracy = ((80+40)/150 = 0.80)
- Precision = (40/(40+20) approx 0.667)
- Recall = (40/(40+10) = 0.80)
- Specificity = (80/(80+20) = 0.80)
- F1 = (2(0.667)(0.80)/(0.667+0.80) approx 0.727)
- Balanced accuracy = ((0.80+0.80)/2 = 0.80)

These are illustrative numbers, not results from the Titanic dataset.

## 5. Threshold-dependent metrics

Many classifiers produce a probability or score rather than only a class label. A threshold converts that score into a predicted class.

For a binary classifier with predicted probability (p):

- Predict positive when (p geq t).
- Predict negative when (p < t).

The default threshold is often 0.5, but it is not automatically the best threshold for every task.

Changing the threshold changes the confusion matrix and therefore changes accuracy, precision, recall, specificity, and F1.

### Threshold trade-off

Lowering the threshold usually increases the number of positive predictions. This can increase recall while reducing precision. The exact effect depends on the model and data.

Threshold selection must be performed using training/validation data or a properly designed validation procedure. Do not repeatedly choose a threshold based on the final test set and then report that same test score as an unbiased estimate.

## 6. ROC curve and ROC-AUC

The Receiver Operating Characteristic (ROC) curve plots:

- True Positive Rate (recall) on the vertical axis.
- False Positive Rate, (FP/(FP+TN)), on the horizontal axis.

Each point corresponds to a classification threshold.

ROC-AUC is the area under the ROC curve. It summarizes how well the model ranks positive examples above negative examples across thresholds. A value near 1 indicates strong ranking discrimination; a value near 0.5 indicates ranking close to random for a balanced interpretation.

ROC-AUC does not measure calibration, does not select a decision threshold, and can look favorable when the negative class is very large. It should be interpreted with the class distribution and task.

## 7. Precision-recall curve and average precision

A precision-recall curve plots precision against recall across thresholds.

It is often especially useful when the positive class is rare and the ability to identify positive cases matters. The baseline precision of a no-skill ranking is related to the positive-class prevalence.

Average Precision (AP) summarizes the precision-recall curve using a weighted average over recall increments. It is not always numerically identical to trapezoidal area under a plotted PR curve; state which summary is reported.

ROC-AUC and AP answer different questions. When positive cases are rare, inspect precision-recall behavior rather than relying on ROC-AUC alone.

## 8. Choosing a metric for the research objective

| Research situation | Metrics to examine | Reason |
|---|---|---|
| Classes are reasonably balanced and error types have similar cost | Accuracy, confusion matrix | Overall correctness with visible error counts |
| False positives are costly | Precision, specificity | Examine false alarms and negative-class recognition |
| False negatives are costly | Recall / sensitivity | Examine missed positive cases |
| Class distribution is uneven | Balanced accuracy, per-class recall, macro-F1 | Avoid letting the majority class dominate the summary |
| Need a precision-recall trade-off | F1, precision-recall curve | Summarizes or visualizes both quantities |
| Need ranking across thresholds | ROC-AUC, average precision | Evaluates score ordering rather than one fixed threshold |
| Multiclass task | Per-class metrics, macro/weighted F1, confusion matrix | Reveals class-specific behavior |

Metric selection should be justified before comparing models. Avoid selecting whichever metric makes a preferred model look best.

## 9. Averaging metrics in multiclass classification

For more than two classes, precision, recall, and F1 can be aggregated in different ways.

- **Macro average:** calculate the metric independently for each class and take the unweighted mean. Each class receives equal weight.
- **Weighted average:** calculate the metric for each class and average using class support as weights. Larger classes contribute more.
- **Micro average:** aggregate true positives, false positives, and false negatives across classes before calculating the metric. In single-label multiclass classification, micro precision, recall, and F1 are equal to accuracy.

Report per-class metrics when class-specific behavior matters. A single average can hide a model's failure on an important class.

## 10. Titanic experiment protocol

We continue using the same dataset and feature candidates as Days 8–11.

| Item | Protocol |
|---|---|
| Dataset | Titanic `train.csv` |
| Target | `Survived` |
| Positive class | 1 — survived |
| Features | `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, `Embarked` (available columns only) |
| Split | Stratified 80/20 holdout |
| Seed | 42 |
| Model | Logistic Regression |
| Preprocessing | Median imputation and scaling for numeric; most-frequent imputation and one-hot encoding for categorical |
| Threshold | 0.50 for the primary classification report |
| Metrics | Accuracy, balanced accuracy, precision, recall, specificity, F1, ROC-AUC, average precision |
| Additional analysis | Confusion matrix and threshold comparison |

Preprocessing is fitted on training data only through a scikit-learn pipeline. ROC-AUC and average precision use predicted probabilities, not hard class labels.

The holdout set is used for evaluation, not for selecting a threshold or tuning the model. The threshold comparison in this chapter is descriptive: it shows how predictions change at predefined thresholds. It must not be used to choose a threshold and then claim an unbiased test result.

## 11. Practical interpretation questions

After running the script or notebook, answer:

1. What proportion of test predictions were correct?
2. How does balanced accuracy compare with ordinary accuracy?
3. How many actual survivors were missed?
4. How many non-survivors were incorrectly predicted to survive?
5. Is precision or recall higher at the 0.50 threshold?
6. What does ROC-AUC say about ranking performance?
7. What does average precision add to the interpretation?
8. How do predicted positive counts change at thresholds 0.30, 0.50, and 0.70?
9. Which metric best answers the stated research question, and why?
10. What conclusions cannot be drawn from one holdout split?

Do not write numerical answers until you have executed the notebook or script.

## 12. Common evaluation mistakes

1. **Using accuracy alone on imbalanced data:** the majority class can dominate the score.
2. **Not defining the positive class:** precision and recall become ambiguous.
3. **Confusing precision with recall:** one measures reliability of positive predictions; the other measures coverage of actual positives.
4. **Ignoring the confusion matrix:** a summary score can hide the types of errors.
5. **Using hard labels for ROC-AUC:** ROC-AUC needs continuous scores or probabilities to evaluate ranking across thresholds.
6. **Choosing a threshold on the test set:** this leaks test information into model selection.
7. **Treating ROC-AUC as calibration:** ranking quality does not mean predicted probabilities are accurate.
8. **Reporting F1 without context:** F1 ignores true negatives and application-specific error costs.
9. **Hiding class-level performance:** macro, weighted, and micro averages can tell different stories.
10. **Comparing metrics from different test sets:** comparisons are not directly controlled.
11. **Reporting too many metrics without a primary objective:** a metric list is not a reasoned evaluation plan.
12. **Overclaiming from one split:** one test sample does not establish stable generalization.

## 13. Evaluation checklist

- [ ] Prediction task and target are defined.
- [ ] Positive class is explicitly identified.
- [ ] Class distribution is inspected.
- [ ] Confusion matrix is reported with clear labels.
- [ ] Metric definitions match the task.
- [ ] Precision and recall are interpreted correctly.
- [ ] Specificity and balanced accuracy are considered where relevant.
- [ ] ROC-AUC and AP use probability/score outputs.
- [ ] Threshold choice is documented and not tuned on the final test set.
- [ ] Per-class metrics are examined for multiclass tasks.
- [ ] Models are compared on the same held-out observations.
- [ ] Limitations and uncertainty are stated.
- [ ] No numerical results are reported before execution.

## 14. Practical exercise

1. Attach the same Titanic dataset used in earlier chapters.
2. Run the notebook from a fresh session, in order.
3. Inspect the class distribution and confirm that class 1 is the positive class.
4. Fit the Logistic Regression pipeline using the documented split.
5. Calculate the listed threshold-0.50 metrics.
6. Plot the confusion matrix, ROC curve, and precision-recall curve.
7. Compare predicted positive counts at thresholds 0.30, 0.50, and 0.70.
8. Write an evidence-based interpretation using the questions above.
9. Explain why the final test set should not be used to select a threshold.
10. State the limitations of a single holdout evaluation.

### Expected deliverables

- Completed notebook with execution outputs.
- Metrics table and confusion matrix.
- ROC and precision-recall plots.
- Threshold comparison table.
- Short interpretation and limitations note.

## Key takeaways

- Metrics describe different aspects of predictive performance.
- The confusion matrix is the foundation for understanding classification errors.
- Precision, recall, specificity, F1, and balanced accuracy are not interchangeable.
- ROC-AUC and average precision evaluate ranking across thresholds.
- Threshold selection must be separated from final test evaluation.
- Metric selection should follow the research objective and error costs.
- Report class-level behavior and limitations instead of relying on one attractive score.

## References & further reading

1. [Scikit-learn — Model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
2. [Scikit-learn — Classification metrics](https://scikit-learn.org/stable/api/sklearn.metrics.html)
3. [Scikit-learn — Precision-recall and ROC metrics](https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics)
4. [Google — Classification: Accuracy, recall, precision](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)
5. [Google — ROC and AUC](https://developers.google.com/machine-learning/crash-course/classification/roc-and-auc)

## Continue the journey

**Previous:** [Day 11 — Reproducibility](../Day-11-Reproducibility/README.md)

**Next:** [Day 13 — Cross Validation](../Day-13-Cross-Validation/README.md) (coming soon)

### Practical implementation

- [Python evaluation metrics script](day_12_evaluation_metrics.py)
- [Day 12 Jupyter / Kaggle notebook](Day-12-Evaluation-Metrics.ipynb)

*The code and notebook are provided for execution. No Titanic performance scores are claimed before running them against the dataset.*
