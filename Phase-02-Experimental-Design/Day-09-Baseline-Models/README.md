# Day 9: Baseline Models

## Why Do We Need a Baseline?

A baseline is a simple, clearly defined method used as a reference for evaluating more involved approaches. It helps answer: **Does a proposed model or change improve on a reasonable starting point?**

A high score alone is not evidence of progress. Results become meaningful when compared with an appropriate reference under the same evaluation conditions.

## Baselines for Classification

- **Dummy classifier:** uses a simple rule, such as always predicting the most frequent class.
- **Simple learned model:** logistic regression provides a compact benchmark.
- **Task-specific rule:** a transparent approach chosen before comparing complex methods.

A dummy baseline is a sanity check, not a claim that the task is solved.

## Research Question

Using the Titanic dataset from Day 8:

**How do a majority-class baseline and logistic regression compare when evaluated on the same held-out data?**

This exercise establishes reference performance. It does not test whether feature selection improves performance; that requires a separate controlled experiment.

## Fair Comparison

1. Use the same target and prediction task for both models.
2. Split data into training and test sets before fitting preprocessing or models.
3. Fit imputers and encoders using training data only.
4. Apply fitted transformations to test data.
5. Evaluate both models on the same test observations and metrics.
6. Exclude columns unavailable at prediction time or likely to reveal the target.
7. Record the split, seed, features, preprocessing, and metrics.

The practical work uses a stratified train/test split and a scikit-learn pipeline to avoid fitting preprocessing on test data.

## Metrics

- **Accuracy:** fraction of predictions that are correct.
- **Precision:** fraction of predicted positive cases that are truly positive.
- **Recall:** fraction of actual positive cases correctly identified.
- **F1-score:** harmonic mean of precision and recall.
- **Confusion matrix:** counts of true and predicted classes.

Accuracy can hide weak performance on a less frequent class. Interpret it alongside precision, recall, F1, and the confusion matrix.

## Limitations

- One train/test split gives one estimate and may vary with the split.
- Titanic is a historical dataset; results do not imply generalization to other populations.
- Feature choices and preprocessing affect results.
- This is a learning benchmark, not a state-of-the-art claim.
- Test data should not be used to select features or tune settings.

## Practical Work

- `day_9_baseline_models.py`: script version for Kaggle with the dataset attached.
- `Day-09-Baseline-Models.ipynb`: guided notebook with data checks, split, baseline models, metrics, and interpretation prompts.

## Challenge

1. Is logistic regression better than the dummy baseline on every metric?
2. What does the confusion matrix reveal that accuracy does not?
3. How might a different random split affect the comparison?
4. How would you evaluate feature selection fairly?
5. Why should preprocessing be fitted only on training data?

## Conclusion

A baseline establishes a reference point. Future experiments should compare against it using the same data split, target, and evaluation procedure. A stronger result is meaningful only when the comparison is fair and limitations are documented.
