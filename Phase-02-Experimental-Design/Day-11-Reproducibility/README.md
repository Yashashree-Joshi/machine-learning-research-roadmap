# Day 11 — Reproducibility in Machine Learning Research

> Part of the **Machine Learning Research Roadmap** series.

## Introduction

A research result is more useful when another person can inspect the procedure, access the same data, recreate the environment, and repeat the experiment. **Reproducibility** is the practice of recording and controlling the details needed to rerun an analysis and check whether it produces consistent results.

A random seed alone does not make an experiment reproducible. Data versions, preprocessing, code, dependencies, split strategy, model configuration, evaluation procedure, and execution environment also matter.

This chapter builds on the controlled comparison from Day 10. We will create a reproducibility record for a Titanic classification experiment without claiming that the experiment has already been executed.

## Learning objectives

By the end of this chapter, you should be able to:

- Explain reproducibility and distinguish it from related terminology.
- Identify sources of randomness in an ML workflow.
- Set and record random seeds where supported.
- fingerprint a dataset and record its provenance.
- Record package versions and experiment configuration.
- save a model and a machine-readable run manifest.
- Explain the limits of bit-for-bit reproducibility across environments.

## 1. What is reproducibility?

Reproducibility means documenting and preserving enough of an analysis workflow that the same study can be rerun and its reported results checked. In computational research, this includes code, data, environment, configuration, and evaluation choices.

A result without its experimental context is difficult to interpret. For example, an accuracy value alone does not tell a reader which dataset version, split, features, preprocessing, or model settings produced it.

## 2. Reproducibility, replicability, and repeatability

Terminology varies between disciplines and publishers. The distinctions below are practical working definitions for this roadmap.

| Term | Working meaning |
|---|---|
| Reproducibility | Re-running the original analysis using the same data and computational procedure, where available. |
| Replicability | Conducting a new study or independent implementation to investigate whether the finding is supported again. |
| Repeatability | Obtaining consistent results when the same procedure is repeated under the same or very similar conditions. |

Always check how a particular journal, conference, or field defines these terms.

## 3. Sources of randomness

Randomness can enter through:

- Train/test splitting.
- Random sampling and shuffling.
- Model initialization and stochastic optimization.
- Data augmentation and dropout.
- Cross-validation fold assignment.
- Parallel or nondeterministic operations in some libraries and hardware backends.

A fixed seed controls supported pseudorandom operations, but it does not guarantee identical results across all package versions, hardware, operating systems, or parallel execution settings.

## 4. Set and record random seeds

Python's `random`, NumPy, and many machine-learning estimators expose seed controls. Set seeds before the operations that use them and pass the same seed explicitly to splitters and estimators.

```python
import random
import numpy as np

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
```

For scikit-learn, pass `random_state=SEED` to functions such as `train_test_split` and estimators that support it.

Do not confuse a fixed seed with robustness. Repeating an experiment across multiple predefined seeds can reveal sensitivity to the split or initialization.

## 5. Dataset provenance and integrity

Record where the dataset came from, its version or retrieval date where known, the file name, relevant schema, and any preprocessing applied.

A cryptographic hash such as SHA-256 can identify the exact file contents used in a run. If even one byte changes, the hash will normally change.

```python
from hashlib import sha256

def sha256_file(path):
    digest = sha256()
    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
```

A hash verifies file identity; it does not prove that the data source is trustworthy, that the data are licensed for your use, or that the data are appropriate for the research question.

## 6. Environment and dependency management

The same code can behave differently when library versions change. Record the Python version and relevant package versions. For a project, use an isolated environment and maintain a dependency file such as `requirements.txt` or a lock file.

Useful commands include:

```bash
python --version
python -m pip freeze > requirements.txt
```

A frozen dependency list helps recreate an environment, although operating-system libraries, hardware drivers, and platform-specific packages may also matter.

## 7. Configuration and experiment logging

Keep experiment choices in one explicit configuration: dataset path, target, feature list, split fraction, seed, model settings, and metrics.

A run manifest should record:
- Dataset file name and SHA-256.
- Python and package versions.
- Random seed and split strategy.
- Target and selected features.
- Model and preprocessing configuration.
- Evaluation metrics and sample counts.
- Output artifact paths.

Avoid recording private data, credentials, tokens, or personally identifying information in public logs.

## 8. Save models and artifacts

Saving a trained model can help preserve a particular fitted state. For scikit-learn, `joblib` is commonly used:

```python
import joblib
joblib.dump(model, "artifacts/model.joblib")
```

Only load serialized artifacts from trusted sources. Pickle-based formats can execute code during loading. A saved model is not a substitute for retaining the training data provenance, code, dependencies, and configuration.

## 9. Practical experiment: reproducible Titanic baseline

We will train a Logistic Regression pipeline on the Titanic training data.

**Research question:** Can we record the data, environment, configuration, and evaluation details needed to rerun a simple Titanic classification baseline?

| Item | Protocol |
|---|---|
| Dataset | Titanic `train.csv` |
| Target | `Survived` |
| Features | `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, `Embarked` (only columns present are used) |
| Split | Stratified 80/20 holdout |
| Seed | 42 |
| Model | Logistic Regression |
| Preprocessing | Median imputation and scaling for numeric features; most-frequent imputation and one-hot encoding for categorical features |
| Metrics | Accuracy, precision, recall, F1 |
| Artifacts | Model file and JSON run manifest |

The pipeline fits preprocessing on training data only. The manifest records the dataset hash and software versions so a later run can be compared. The script does not assert a performance score in advance.

## 10. Interpreting reproducibility checks

After running the script twice with the same data and compatible environment, compare:
1. Dataset SHA-256 and row/column counts.
2. Python and package versions.
3. Configuration and split details.
4. Test-set metrics.
5. Saved artifacts and their provenance.

If the metrics differ, investigate changed data, dependency versions, configuration, random operations, or nondeterministic backend behavior. Do not silently overwrite a previous run record when comparing runs.

## 11. Common mistakes

1. Setting only one seed and assuming every source of randomness is controlled.
2. Failing to record the exact dataset version.
3. Saving a model without the preprocessing pipeline.
4. Recording package names but not versions.
5. Changing the split or features between comparisons.
6. Using the test set repeatedly to make development decisions.
7. Treating a matching hash as proof of data quality or provenance.
8. Publishing credentials, private data, or sensitive logs.
9. Claiming bit-for-bit reproducibility across different hardware without testing it.
10. Reporting a result without the configuration and limitations needed to interpret it.

## 12. Reproducibility checklist

- [ ] Research question and protocol are written before evaluation.
- [ ] Dataset source and version are documented.
- [ ] Dataset file hash is recorded.
- [ ] Target and feature columns are recorded.
- [ ] Random seeds are set and recorded where applicable.
- [ ] Train/test split strategy and sizes are recorded.
- [ ] Preprocessing is fitted on training data only.
- [ ] Model configuration is recorded.
- [ ] Python and package versions are recorded.
- [ ] Metrics and sample counts are saved.
- [ ] Model and run manifest are saved safely.
- [ ] Limitations and environment differences are documented.

## Practical exercise

1. Attach the Titanic dataset used in Day 8 to your Kaggle notebook.
2. Run the notebook from the first cell in a fresh session.
3. Save the generated run manifest and model artifact.
4. Restart the session and run the notebook again with the same data and configuration.
5. Compare the dataset hash, environment versions, configuration, and metrics.
6. Change the seed deliberately and observe which parts of the record change.
7. Write a short note explaining what was reproducible and what may vary.

**Expected deliverable:** a run manifest, saved pipeline, and a short evidence-based reproducibility note. Do not invent results if the notebook has not been executed.

## Key takeaways

- Reproducibility requires more than a random seed.
- Data provenance and file hashes help identify the exact input.
- Dependency and environment versions affect computational results.
- Configuration and run manifests make experiments auditable.
- Save the full preprocessing-and-model pipeline, not just the estimator.
- Reproducibility has limits across platforms and hardware; document them honestly.

## References & further reading

1. [Scikit-learn — Controlling randomness](https://scikit-learn.org/stable/common_pitfalls.html#controlling-randomness)
2. [Scikit-learn — Model persistence](https://scikit-learn.org/stable/model_persistence.html)
3. [Python — venv: Creation of virtual environments](https://docs.python.org/3/library/venv.html)
4. [Python — hashlib](https://docs.python.org/3/library/hashlib.html)
5. [NumPy — Random sampling](https://numpy.org/doc/stable/reference/random/index.html)
6. [Goodman et al. (2016) — What does research reproducibility mean?](https://doi.org/10.1126/scitranslmed.aaf5027)

## Continue the journey

**Previous:** [Day 10 — Experimental Methodology](../Day-10-Experimental-Methodology/README.md)

**Next:** [Day 12 — Evaluation Metrics](../Day-12-Evaluation-Metrics/README.md) (coming soon)

### Practical implementation

- [Python reproducibility script](day_11_reproducibility.py)
- [Day 11 Jupyter / Kaggle notebook](Day-11-Reproducibility.ipynb)
- [Reproducibility workflow diagram](assets/reproducibility-workflow.svg)

⭐ Record the process. Preserve the evidence. Make the experiment checkable.
