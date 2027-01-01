# Day 11 — Reproducibility in Machine Learning Research

> Part of the **Machine Learning Research Roadmap** series.

---

## Introduction

A machine learning result is useful only when its experimental context is clear. A reported accuracy value, for example, does not explain which dataset version was used, how the data were split, which features were selected, how missing values were handled, which model settings were chosen, or which software versions produced the result.

**Reproducibility** is the practice of preserving and documenting the materials and decisions needed to rerun a computational analysis and check its outputs. In machine learning, this means treating data, code, configuration, environment, evaluation procedure, and generated artifacts as parts of the experiment.

A random seed is helpful, but it is only one part of reproducibility. The same seed cannot compensate for a changed dataset, a different preprocessing procedure, updated dependencies, or a modified train/test split.

This chapter builds on Day 10 — Experimental Methodology. We will use a Titanic classification baseline to demonstrate how to record an experiment in a way that another person can inspect and rerun. The chapter provides code and a notebook for practice; no model score is claimed until the experiment is actually executed.

---

## Learning objectives

By the end of this chapter, you should be able to:

- Explain computational reproducibility and distinguish it from related terms.
- Identify where randomness enters a machine learning workflow.
- Set and record random seeds for supported operations.
- Record dataset provenance and calculate a file checksum.
- Explain why software versions and execution environments matter.
- Store experiment settings in a clear, structured record.
- Understand the purpose and limitations of run manifests.
- Save a complete preprocessing-and-model pipeline.
- Compare two runs and investigate differences.
- Report reproducibility limitations without overclaiming.

---

## 1. What is reproducibility?

Reproducibility means preserving enough information about a study so that its computational procedure can be run again and its reported results can be checked.

A reproducible ML experiment should make it possible to answer questions such as:

1. Which dataset and version were used?
2. Which observations were included or excluded?
3. What was the target variable?
4. Which input features were used?
5. How were training, validation, and test data created?
6. Which preprocessing operations were applied, and where were they fitted?
7. Which algorithm and hyperparameters were used?
8. Which random seeds were set?
9. Which software and hardware environment was used?
10. Which metrics and artifacts were produced?

If these details are missing, a researcher may be unable to determine why a rerun produces different results.

### Reproducibility is not just rerunning code

A script may run successfully twice and still fail to support a meaningful reproduction if the input data or experiment configuration has changed. Reproducibility requires checking the complete procedure, not only whether the code finishes without an error.

---

## 2. Reproducibility, replicability, and repeatability

These terms are not used identically by every discipline, journal, or research community. The following are practical working definitions for this roadmap.

| Term | Working meaning | Example |
|---|---|---|
| Reproducibility | Re-running the original computational analysis using the same data and documented procedure. | Run the same training pipeline again with the same dataset file and configuration. |
| Replicability | Conducting an independent study or implementation to investigate whether the finding is supported again. | Implement the method independently or test the research question on a new dataset. |
| Repeatability | Obtaining consistent results when the same procedure is repeated under the same or very similar conditions. | Run the same experiment multiple times under a controlled environment. |

### Why the distinction matters

Suppose a study reports that a model performs better than a baseline.

- Reproducing the study checks whether the original computational procedure can generate the reported result.
- Replicating the study investigates whether the finding is supported by an independent implementation, sample, or study.
- Repeating the experiment checks how stable the outcome is across repeated runs under defined conditions.

Always follow the terminology used by the publication or research community you are working with.

---

## 3. What needs to be preserved?

A reproducible experiment usually has several connected components.

| Component | What to preserve | Why it matters |
|---|---|---|
| Data | Source, version, file name, checksum, schema | Identifies the input used |
| Code | Scripts, notebooks, helper functions, repository revision | Records the implemented procedure |
| Configuration | Target, features, split, seed, hyperparameters | Makes experiment choices explicit |
| Environment | Python, package versions, operating system and relevant hardware | Helps explain software-dependent differences |
| Evaluation | Metrics, test-set definition, sample counts | Makes comparisons interpretable |
| Artifacts | Model, plots, logs and run manifest | Preserves outputs from a particular run |

These parts should be kept together or linked through a clear experiment identifier.

### A practical folder structure

One possible organization is:

```text
experiment/
├── README.md
├── requirements.txt
├── config.json
├── data/
│   └── README.md
├── src/
│   └── train.py
├── notebooks/
│   └── experiment.ipynb
└── artifacts/
    ├── model.joblib
    └── run_manifest.json
```

Do not commit a dataset to a public repository unless its license, privacy conditions, and redistribution terms permit it. A data README can describe how to obtain the dataset instead.

---

## 4. Sources of randomness in machine learning

Randomness can enter at multiple stages.

### 4.1 Data splitting

Functions such as `train_test_split` may shuffle observations before creating subsets. Different random states can produce different training and test observations.

### 4.2 Sampling and shuffling

Mini-batch training, random sampling, and data-loader shuffling may change the order in which observations are processed.

### 4.3 Model initialization and optimization

Some algorithms initialize parameters randomly or use stochastic optimization. Different initial states can lead to different fitted models.

### 4.4 Data augmentation and dropout

Computer vision and deep learning workflows may randomly transform training examples or deactivate units during training.

### 4.5 Cross-validation

When folds are shuffled, the random state can affect which observations appear in each fold.

### 4.6 Parallel and hardware operations

Some numerical operations may be nondeterministic because of parallel execution, hardware kernels, or backend implementation details.

**Important:** Not every ML algorithm uses randomness in every run. Identify the operations in your own workflow rather than assuming every component needs a seed.

---

## 5. Setting and recording random seeds

A seed initializes a pseudorandom number generator. When the same generator, seed, and compatible execution conditions are used, the generator can produce the same sequence of pseudorandom values.

Python's `random` module and NumPy provide seed controls:

```python
import random
import numpy as np

SEED = 42

random.seed(SEED)
np.random.seed(SEED)
```

For scikit-learn, pass the seed to functions and estimators that expose a `random_state` parameter:

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=SEED,
    stratify=y
)
```

### Why use stratification?

For classification, stratification attempts to preserve the class proportions in each split. It can make the train/test distribution more comparable, particularly when classes are imbalanced.

Stratification does not guarantee that every small dataset can be split successfully. Each class must have enough observations for the requested split.

### A seed is not a guarantee of universal determinism

A fixed seed does not guarantee bit-for-bit identical results across different library versions, operating systems, CPU/GPU devices, parallel settings, or nondeterministic operations.

For deep learning, additional controls may be required for framework-specific random generators, data loaders, CUDA operations, and backend settings. Those controls are framework- and version-dependent.

### Fixed seed versus repeated seeds

A fixed seed helps reproduce a particular run. It does not tell you whether the result is sensitive to the choice of seed.

For a robustness study, define several seeds before running the experiment, report all runs, and summarize the variation. Do not select only the seed that gives the most favorable result.

---

## 6. Dataset provenance and integrity

Dataset provenance describes where data came from and how they were obtained and prepared.

Record details such as:

- Dataset name and source.
- Version, release, or retrieval date, where available.
- Original file name and format.
- Number of rows and columns.
- Target and feature definitions.
- Filtering, cleaning, or transformation steps.
- License and permitted use.
- Any known limitations or collection biases.

### 6.1 Why a dataset hash is useful

A checksum can help identify whether two files contain exactly the same bytes. SHA-256 is a commonly used cryptographic hash function.

```python
from hashlib import sha256

def sha256_file(path):
    digest = sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()
```

The resulting hash can be stored in the run manifest.

### 6.2 What a hash does not tell you

A matching SHA-256 hash is evidence that the files have the same contents. It does not establish:

- Whether the dataset came from a trustworthy source.
- Whether the data are correct or representative.
- Whether the data are free from bias.
- Whether the dataset license permits your intended use.
- Whether the preprocessing code is correct.

A checksum is an integrity identifier, not a full provenance record.

---

## 7. Environment and dependency management

Machine learning code depends on libraries and system components. A change in a package version may affect defaults, numerical behavior, supported parameters, or model serialization.

### 7.1 Record the Python version

```bash
python --version
```

### 7.2 Record installed Python packages

```bash
python -m pip freeze > requirements.txt
```

This records installed package versions in the current environment. Review the resulting file before sharing it; it may contain unrelated packages or environment-specific dependencies.

### 7.3 Use an isolated environment

A virtual environment reduces conflicts between project dependencies.

```bash
python -m venv .venv
```

Activate it using the command appropriate for your operating system, then install the project's dependencies.

### 7.4 What else can affect execution?

A Python requirements file may not capture every dependency. Reproduction can also depend on:

- Operating system and system libraries.
- CPU or GPU model.
- GPU driver and CUDA versions.
- BLAS or other numerical backends.
- Environment variables.
- Hardware-specific deterministic settings.

For small scikit-learn experiments, recording Python and core package versions is a useful starting point. Larger deep-learning experiments may need more detailed environment capture.

---

## 8. Configuration management

Experiment settings should be explicit rather than scattered throughout a notebook.

For the Titanic experiment, the configuration includes:

| Setting | Value |
|---|---|
| Dataset | Titanic `train.csv` |
| Target | `Survived` |
| Candidate features | `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, `Embarked` |
| Test fraction | 0.20 |
| Split method | Stratified holdout |
| Random seed | 42 |
| Model | Logistic Regression |
| Maximum iterations | 1000 |
| Numeric preprocessing | Median imputation and standard scaling |
| Categorical preprocessing | Most-frequent imputation and one-hot encoding |

A structured configuration makes it easier to see whether two experiments differ in one intended factor or in several unrelated factors.

For larger projects, settings can be stored in JSON, YAML, TOML, or a Python configuration module. Whatever format is selected, keep the configuration under version control and record which version was used for each run.

---

## 9. Experiment logging and run manifests

A **run manifest** is a structured record of a particular experiment execution. It can be saved as JSON so that it is readable by both people and programs.

A useful manifest may contain:

| Field | Example information |
|---|---|
| Experiment name | Titanic Logistic Regression baseline |
| Dataset | File name and SHA-256 |
| Data details | Row count and columns used |
| Configuration | Target, features, seed, split and model settings |
| Environment | Python and package versions |
| Evaluation | Metrics and train/test sample counts |
| Artifacts | Model and manifest paths |
| Limitations | Known constraints on interpretation |

The Day 11 implementation writes a JSON manifest containing these details.

### Why log more than the metric?

Suppose two runs report different F1-scores. If the manifest records only F1, it is difficult to investigate the difference. If it also records the dataset hash, package versions, features, split, and seed, you have more evidence to identify what changed.

### Protect sensitive information

Do not place credentials, API keys, private records, personal information, or confidential dataset contents in public logs or manifests. Record only what is necessary to identify and understand the experiment.

---

## 10. Saving models and experiment artifacts

A trained model is an artifact produced by an experiment. Saving it can preserve the fitted state for later inspection or inference.

For scikit-learn, `joblib` is commonly used:

```python
import joblib

joblib.dump(model, "artifacts/model.joblib")
```

### Save the complete pipeline

If preprocessing is part of the model workflow, save the full scikit-learn pipeline rather than saving only the final estimator. The pipeline includes the transformations needed before prediction.

### Serialization safety

Joblib uses Python serialization mechanisms related to pickle. Loading an untrusted serialized artifact can execute arbitrary code. Load model files only from trusted sources.

### Keep the model with its context

A model file alone does not explain how it was trained. Preserve the associated code revision, dataset identity, configuration, environment details, and evaluation record.

---

## 11. Version control and experiment history

Version control helps track how the experiment changes over time.

For a Git-based project:

- Commit code and configuration changes.
- Use descriptive commit messages.
- Keep the experiment script and notebook aligned.
- Record the repository commit or release associated with a reported run.
- Avoid silently replacing an earlier result when comparing experiments.

Large datasets and generated model artifacts may be better stored in an appropriate data or artifact store rather than committed directly to Git. Follow repository size, licensing, and privacy constraints.

A notebook can contain both code and output. Before committing, check whether its output includes private information, excessive logs, or stale results from a different dataset version.

---

## 12. Practical experiment: reproducible Titanic baseline

We will train a Logistic Regression pipeline using the Titanic training dataset.

### Research question

> Can we record the data, environment, configuration, and evaluation details needed to rerun a simple Titanic classification baseline?

### Experimental protocol

| Item | Protocol |
|---|---|
| Dataset | Titanic `train.csv` |
| Target | `Survived` |
| Features | `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, `Embarked` (only columns present are used) |
| Split | Stratified 80/20 holdout |
| Seed | 42 |
| Model | Logistic Regression |
| Numeric preprocessing | Median imputation and standard scaling |
| Categorical preprocessing | Most-frequent imputation and one-hot encoding |
| Evaluation | Accuracy, precision, recall, F1-score |
| Saved outputs | Fitted pipeline and JSON run manifest |

### Workflow

```text
Titanic train.csv
       |
       v
Record file name and SHA-256
       |
       v
Select target and available features
       |
       v
Create stratified train/test split
       |
       v
Fit preprocessing and Logistic Regression
on training data only
       |
       v
Evaluate on held-out test data
       |
       v
Save model and run manifest
       |
       v
Rerun and compare experiment records
```

### What the implementation records

The Python script and notebook:

1. Locate the Titanic training CSV.
2. Check that the target and expected features are available.
3. Remove rows with missing target labels.
4. Set and use a fixed random seed.
5. Create a stratified train/test split.
6. Fit imputation, scaling, encoding, and Logistic Regression within a pipeline.
7. Calculate accuracy, precision, recall, and F1-score.
8. Calculate the dataset's SHA-256 checksum.
9. Record Python and package versions.
10. Save the fitted pipeline and a JSON run manifest.

The pipeline fits preprocessing on training data only. The manifest records details that can be compared with a later run. The implementation does not assume or publish a performance result before execution.

---

## 13. How to check whether two runs are reproducible

Run the script or notebook twice using the same dataset and configuration in compatible environments. Preserve the manifest from each run so that they can be compared.

### Compare the following

| Check | Expected comparison |
|---|---|
| Dataset hash | Should match if the exact same file was used |
| Dataset row count | Should match if the same filtering was applied |
| Feature list | Should match |
| Target | Should match |
| Split strategy and seed | Should match |
| Model settings | Should match |
| Package versions | Should match for a controlled environment |
| Train/test sample counts | Should match |
| Metrics | Should be consistent when the procedure is deterministic under the environment |
| Saved model | May be compared or tested for equivalent predictions; file bytes need not always match |

### If results differ

Investigate systematically:

1. Was the exact same dataset file used?
2. Did the dataset hash change?
3. Were rows filtered in the same way?
4. Were the same features and target selected?
5. Was the same split strategy and seed used?
6. Did package or Python versions change?
7. Were any operations nondeterministic?
8. Did the code or configuration change between runs?

Do not change multiple settings at once while trying to identify the cause. Record the difference and investigate it deliberately.

### Reproducibility versus robustness

If two runs with the same configuration agree, that supports reproducibility under those conditions. It does not establish that the model is robust to different data samples or random seeds.

Robustness requires a separate evaluation design, such as predefined repeated seeds or cross-validation. Those topics will be developed in later chapters.

---

## 14. Common mistakes in reproducible ML research

1. **Setting only one seed:** Other libraries, estimators, data loaders, or hardware operations may have independent randomness.
2. **Not recording the dataset version:** A file with the same name may contain different observations.
3. **Saving only the estimator:** The preprocessing required to transform new data may be lost.
4. **Ignoring package versions:** Updated dependencies can change behavior or compatibility.
5. **Changing the split between comparisons:** The observed difference may be caused by different test observations.
6. **Using the test set repeatedly:** Repeated tuning against test results turns the test set into part of the development process.
7. **Treating a hash as data validation:** A checksum identifies file contents; it does not establish data quality or correctness.
8. **Keeping undocumented notebook state:** A notebook may depend on variables created by cells run out of order.
9. **Overwriting previous run records:** This removes the evidence needed to compare runs.
10. **Publishing sensitive information:** Logs and manifests should not expose private data or credentials.
11. **Claiming universal determinism:** Results can vary across hardware, operating systems, and software versions.
12. **Reporting only the best run:** Selective reporting hides variability and weakens the evidence.

---

## 15. Reproducibility checklist

Use this checklist before sharing or reporting an experiment.

### Data

- [ ] Dataset source is recorded.
- [ ] Dataset version or retrieval details are recorded where available.
- [ ] File name and SHA-256 checksum are recorded.
- [ ] Target and feature columns are documented.
- [ ] Filtering and preprocessing decisions are documented.
- [ ] License and privacy requirements have been considered.

### Code and configuration

- [ ] Code is saved in version control.
- [ ] The experiment configuration is explicit.
- [ ] Random seeds are recorded where applicable.
- [ ] Split strategy and sample counts are recorded.
- [ ] Model and preprocessing settings are documented.
- [ ] Notebook cells can be run in order from a clean session.

### Environment and outputs

- [ ] Python and relevant package versions are recorded.
- [ ] Relevant hardware or platform details are recorded.
- [ ] Evaluation metrics and sample counts are saved.
- [ ] The complete preprocessing-and-model pipeline is saved.
- [ ] A run manifest is saved with the artifacts.
- [ ] Sensitive data and credentials are excluded.

### Interpretation

- [ ] Results are compared across runs where appropriate.
- [ ] Differences are investigated rather than hidden.
- [ ] Limitations are stated.
- [ ] Claims do not exceed the evidence.

---

## 16. Practical exercise

Use the Titanic dataset from Day 8.

### Tasks

1. Attach the same Titanic dataset to your Kaggle notebook.
2. Open the Day 11 notebook and run all cells in order from a fresh session.
3. Check the dataset path, target column, and feature columns.
4. Generate the dataset SHA-256 checksum.
5. Record the Python and package versions.
6. Train the Logistic Regression pipeline using the documented split and seed.
7. Save the fitted pipeline and run manifest.
8. Restart the session and repeat the experiment with the same data and configuration.
9. Compare the two manifests.
10. Change the seed deliberately and run again.
11. Explain which parts of the experiment record changed and why.
12. Write a short note about the limits of reproducibility in your environment.

### Expected deliverables

- A completed notebook with execution outputs.
- A saved model pipeline.
- A JSON run manifest.
- A short comparison of the repeated runs.
- A brief explanation of limitations.

**Do not invent results.** If a run has not been executed, leave the result unreported and state that execution is pending.

---

## 17. Key takeaways

- Reproducibility requires preserving data, code, configuration, environment, and evaluation details.
- A fixed random seed helps control supported randomness but does not guarantee universal determinism.
- Dataset provenance and file hashes help identify the exact input used.
- Package and environment versions can affect computational behavior.
- A run manifest makes experiment settings and outputs easier to inspect.
- Saving the complete preprocessing-and-model pipeline preserves the prediction workflow.
- Repeated runs with the same configuration check reproducibility under those conditions.
- Robustness across different samples or seeds requires additional experiments.
- Research claims should reflect what was actually executed and observed.

---

## 18. Research challenges: make reproducibility measurable

The core Day 11 experiment records one controlled run. These extensions turn that record into a small investigation. They are optional exercises and do not replace the original baseline.

### Challenge A — Dataset fingerprint

1. Run the original Day 11 script and note the SHA-256 checksum in its JSON manifest.
2. Copy the CSV to a second location without changing its contents and calculate the checksum again.
3. Make a separate copy and change one cell in that copy only. Calculate its checksum.
4. Compare the three hashes.

**Questions:** Which files have identical fingerprints? What does a changed fingerprint establish, and what does it not establish about data quality or provenance?

### Challenge B — Five predefined seeds

Run day_11_research_challenges.py. It uses the predefined seeds 11, 23, 42, 57, 81, saves per-seed metrics to a CSV, and writes a JSON summary containing the mean, sample standard deviation, minimum, and maximum.

The script deliberately creates a new stratified holdout split for each seed. Therefore, differences reflect changes in test-set composition as well as any estimator randomness. This is a sensitivity exercise, not cross-validation and not a confidence interval.

**Questions:**
- Which metric varies most across the five runs?
- Is the mean alone enough to describe the results?
- What does the range tell you about sensitivity to the split?
- Why should all predefined seeds be reported rather than only the best one?

### Challenge C — Reproduction hand-off

Ask another person to run the experiment using only the repository instructions and recorded configuration. Do not send them undocumented notebook state or manually edited outputs.

Ask them to report:
- Dataset SHA-256 and row count.
- Python and package versions.
- The five-seed results.
- Any setup changes or errors they encountered.

Compare their record with yours. Explain any differences rather than silently changing the protocol.

### Challenge D — Controlled environment change

Create a separate environment and install the documented dependencies. Run the same experiment without changing the data, features, seeds, or protocol. Compare the environment records and metrics. Do not assume that matching seeds guarantee identical results across all environments.

### Challenge deliverables

- Original Day 11 run manifest.
- Dataset fingerprint comparison notes.
- Five-seed results CSV and summary JSON generated by execution.
- A short reproduction hand-off report.
- A paragraph describing limitations and observed differences.

**Execution honesty:** these files define the experiment. They do not contain precomputed Titanic scores. Run them with the dataset before reporting numerical findings.

---

## References & further reading

1. [Scikit-learn — Controlling randomness](https://scikit-learn.org/stable/common_pitfalls.html#controlling-randomness)
2. [Scikit-learn — Model persistence](https://scikit-learn.org/stable/model_persistence.html)
3. [Scikit-learn — Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
4. [Python — venv: Creation of virtual environments](https://docs.python.org/3/library/venv.html)
5. [Python — hashlib](https://docs.python.org/3/library/hashlib.html)
6. [NumPy — Random sampling](https://numpy.org/doc/stable/reference/random/index.html)
7. [Goodman et al. (2016) — What does research reproducibility mean?](https://doi.org/10.1126/scitranslmed.aaf5027)

---

## Continue the journey

**Previous:** [Day 10 — Experimental Methodology](../Day-10-Experimental-Methodology/README.md)

**Next:** [Day 12 — Evaluation Metrics](../Day-12-Evaluation-Metrics/README.md) (coming soon)

### Practical implementation

- [Python reproducibility script](day_11_reproducibility.py)
- [Day 11 Jupyter / Kaggle notebook](Day-11-Reproducibility.ipynb)
- [Reproducibility workflow diagram](assets/reproducibility-workflow.svg)
- [Five-seed and dataset fingerprint challenge script](day_11_research_challenges.py)

⭐ Record the process. Preserve the evidence. Make the experiment checkable.
