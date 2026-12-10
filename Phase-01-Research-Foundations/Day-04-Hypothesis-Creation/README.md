# 🧪 Day 4 — Hypothesis Creation

Part of the Machine Learning Research Roadmap series.

> A research question identifies what we want to investigate. A hypothesis predicts what we expect to happen.

---

In Day 3, we learned how to formulate strong research questions.

A research question alone is not enough.

Researchers also need a hypothesis — a testable prediction that can be evaluated using evidence.

In this chapter, we'll learn how to create strong hypotheses and connect them to research questions.
---
# 🤔 Why Do Researchers Need Hypotheses?

Imagine we observe the following pattern in the Titanic dataset:

Women appear to survive more often than men.

---

Several explanations are possible:

### Explanation A

Women were prioritized during evacuation.

### Explanation B

Women happened to be younger on average.

### Explanation C

Passenger class was associated with the outcome rather than gender.

---

At this stage, we do not know which explanation is correct.

---
# 🔮 A Hypothesis is a Testable Prediction

A hypothesis is a statement that predicts what we expect to happen.

Unlike observations, hypotheses can be tested using evidence.

---

## Observation

Female passengers appear to survive more often than male passengers.

---

## Hypothesis

Female passengers will have a higher survival probability than male passengers.

---

## Future Experiment

Use Titanic data

↓

Analyze survival rates

↓

Reject or fail to reject the null hypothesis (H₀)

---

### Key Idea

A good hypothesis can be proven wrong.

If a statement cannot be tested, it is not a scientific hypothesis.

---

# ❌ Weak vs ✅ Strong Hypotheses

## Weak Hypothesis

```text
Machine learning is useful.
```

Problems:

- Too vague
- Not measurable
- Difficult to test

---

## Strong Hypothesis

```text
Feature selection will improve Titanic survival prediction performance.
```

Why it is better:

- Specific
- Measurable
- Testable
- Directly connected to an experiment

---

### Quick Rule

A good hypothesis should make a clear prediction that can be supported or rejected using data.

---
# 🛠️ How to Create a Hypothesis

Creating a hypothesis is a structured process.

---

## Step 1 — Start with an Observation

Example:

Female passengers appear to survive more often than male passengers.

---

## Step 2 — Ask a Research Question

Example:

Is passenger gender associated with survival probability?

---

## Step 3 — Make a Prediction

Example:

Female passengers will have a higher survival probability than male passengers.

---

## Step 4 — Write the Hypothesis

Example:

Passenger gender is associated with survival probability.

---

### Formula

Observation

↓

Research Question

↓

Prediction

↓

Hypothesis

---

## Another Example

Observation:

Older passengers appear less likely to survive.

Research Question:

Is passenger age associated with survival probability?

Prediction:

Younger passengers will have higher survival rates.

Hypothesis:

Passenger age is associated with survival outcomes.

---



Researchers need a way to transform observations into testable predictions.

This is where hypotheses become important.

---
# ⚖️ Null Hypothesis vs Alternative Hypothesis

Researchers rarely test a hypothesis directly.

Instead, they compare two competing statements.

---

## Null Hypothesis (H₀)

The null hypothesis assumes that there is no difference or relationship.

### Titanic Example

```text
Male and female passengers have equal survival probabilities.
```

---

## Alternative Hypothesis (H₁)

The alternative hypothesis assumes that a difference or relationship exists.

### Titanic Example

```text
Passenger gender is associated with survival probability.
```

---

## Another Example

Research Question:

```text
Does feature selection improve Titanic survival prediction performance?
```

### H₀

```text
Feature selection has no effect on model performance.
```

### H₁

```text
Feature selection improves model performance.
```

---

### Why Do We Need Both?

Research is not about proving ourselves right.

Research is about collecting evidence and determining which statement is better supported by data.

---

# 🎯 Building H₀ and H₁ Step-by-Step

Research Question:

```text
Is passenger class associated with survival probability?
```

---

### Step 1 — Create H₀

```text
Survival probabilities are equal across passenger classes.
```

---

### Step 2 — Create H₁

```text
Passenger class is associated with survival probability.
```

---

### Another Example

Research Question:

```text
Is passenger age associated with survival probability?
```

**Important:** The Titanic dataset is observational. A statistical association between gender, age, or passenger class and survival does not by itself establish that any of these factors caused the observed outcome.

### H₀

```text
The mean ages of survivors and non-survivors are equal.
```

### H₁

```text
Passenger age is associated with survival probability.
```

---

### Quick Rule

H₀ usually represents:

- No difference
- No relationship

H₁ usually represents:

- A difference exists
- A relationship exists

---
# ⚠️ Common Beginner Mistakes

Many beginners struggle with hypothesis creation.

---

## ❌ Confusing a Question with a Hypothesis

Question:

```text
Is passenger gender associated with survival probability?
```

Hypothesis:

```text
Passenger gender is associated with survival probability.
```

A question is not a hypothesis.

---

## ❌ Making Predictions That Cannot Be Tested

Example:

```text
Machine learning will change the world.
```

Problem:

- Too broad
- Cannot be measured
- Difficult to test

---

## ❌ Being Too Vague

Example:

```text
Age is important.
```

Better:

```text
Passenger age is associated with survival outcomes.
```

---

## ❌ Writing Biased Hypotheses

Researchers should create testable predictions rather than assumptions they want to prove.

The goal is evidence, not confirmation.\

---

# 🎯 Day 4 Challenge

Using the Titanic dataset, create hypotheses for the following research questions.

---

## Question 1

Is passenger age associated with survival probability?

### Your Hypothesis

_____________________________

---

## Question 2

Is passenger class associated with survival probability?

### Your Hypothesis

_____________________________

---

## Question 3

Is passenger gender associated with survival probability?

### Your Hypothesis

_____________________________



### Bonus Challenge

For one of the questions above:

- Write H₀
- Write H₁
---

# ✅ Key Takeaways

- A hypothesis is a testable prediction.
- Research questions and hypotheses are not the same thing.
- Strong hypotheses are specific, measurable, and testable.
- Researchers often create both H₀ and H₁.
- Evidence determines whether a hypothesis is supported or rejected.

---

### Remember

Observation

↓

Research Question

↓

Prediction

↓

Hypothesis

↓

Experiment

---

# 📚 References & Further Reading

The concepts presented in this chapter are based on established research methodology, hypothesis formulation, and scientific investigation practices.

1. Creswell, J. W., & Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (7th ed.). SAGE Publications.

2. Booth, W. C., Colomb, G. G., & Williams, J. M. (2016). *The Craft of Research* (4th ed.). University of Chicago Press.

3. Kumar, R. (2020). *Research Methodology: A Step-by-Step Guide for Beginners* (5th ed.). SAGE Publications.

4. Trochim, W. M. K., Donnelly, J. P., & Arora, K. (2016). *Research Methods: The Essential Knowledge Base* (2nd ed.). Cengage Learning.

5. Montgomery, D. C., & Runger, G. C. (2018). *Applied Statistics and Probability for Engineers* (7th ed.). Wiley.

6. National Institutes of Health (NIH). *Research Methods Resources*. https://researchtraining.nih.gov

7. American Psychological Association (APA). *APA Style*. https://apastyle.apa.org

---

**Note:** This chapter focuses on developing clear, testable hypotheses and understanding the role of null (H₀) and alternative (H₁) hypotheses in the research process. The Titanic dataset is used only as an educational example to demonstrate hypothesis creation. Formal hypothesis testing, statistical significance, and p-value analysis are covered in later stages of the research workflow.

---

# 🚀 Next Chapter

## Day 5 — Literature Review

Researchers do not work in isolation.

Before conducting a study, they examine existing research to understand:

- What is already known
- What has already been tested
- What gaps still exist

In the next chapter, we'll learn how to perform an effective literature review and avoid reinventing work that already exists.

---
# 📓 Companion Kaggle Notebook

A practical notebook version of this chapter will be available on Kaggle.

🔗 Kaggle Notebook: *([Day 4 kaggle Notebook](https://www.kaggle.com/code/yashashree01/day-4-hypothesis-creation))*

The notebook will include:

- Creating hypotheses from real Titanic observations
- Good vs Bad Hypotheses
- Null vs Alternative Hypotheses
- Hypothesis-building exercises
- Data-driven prediction examples
---

## 🚀 Continue the Journey

### Previous Chapter

← [Day 3 — Research Question Formulation](../Day-03-Research-Question-Formulation)

---

### Next Chapter

➡️ Day 5 — Literature Review

[Day 5 — Literature Review](https://github.com/Yashashree-Joshi/machine-learning-research-roadmap/tree/main/Phase-01-Research-Foundations/Day-05-Literature-Review)

---

## 📚 Machine Learning Research Roadmap

🏠 [Repository Homepage](../../README.md)
