# 🔎 Day 7: Identifying Research Gaps

## Introduction

Reading research papers helps us understand what has already been discovered. But research does not stop at understanding existing work.

The next question is:

> **What is still missing?**

A **research gap** is an unanswered question, limitation, inconsistency, or insufficiently explored area within existing research that may provide an opportunity for further investigation.

Finding a research gap is an important research skill. A candidate gap must be supported by a careful review of existing work; it should not be assumed to exist simply because a researcher has not encountered a study on the topic.

In this chapter, we'll learn how to move from:

**Existing Research → Limitations → Unanswered Questions → Research Gaps → New Research Ideas**

The goal is not to find a gap simply for the sake of finding one. A useful research gap should be meaningful, researchable, and connected to a problem worth investigating.
## 🔍 What Is a Research Gap?

A **research gap** is something that is missing, unclear, inconsistent, or insufficiently explored in existing research.

When researchers read multiple papers, they don't only ask:

> "What did previous researchers discover?"

They also ask:

> "What haven't they answered yet?"

That unanswered area can become a **research gap**.

---

### 🧩 Think of It Like a Puzzle

Imagine that existing research gives us:

🧩 🧩 🧩 🧩 🧩

But one important piece is still missing:

❓

That missing piece represents an opportunity for further research.

---

## 📌 Common Types of Research Gaps

### 1️⃣ Knowledge Gap

Something has not been studied or understood sufficiently.

**Example:**

Several studies investigate disease prediction using medical images, but very little research examines how the model performs across different demographic groups.

---

### 2️⃣ Methodological Gap

Existing studies use a particular method, but alternative methods have not been sufficiently explored.

**Example:**

Most existing studies use traditional machine learning models, while the effectiveness of newer deep learning approaches remains unclear.

---

### 3️⃣ Contextual Gap

A method has been studied in one context but not another.

**Example:**

A machine learning approach performs well on international datasets, but its effectiveness on Indian healthcare data has not been thoroughly investigated.

---

### 4️⃣ Data Gap

Existing research relies on limited, incomplete, or narrow datasets.

**Example:**

Previous studies use small datasets collected from a single institution, making it difficult to determine whether the findings generalize to larger populations.

---

### 5️⃣ Contradictory Findings

Different studies report different or conflicting results.

**Example:**

Some studies report that Feature X significantly improves prediction performance, while others find little or no improvement.

This disagreement creates an opportunity for further investigation.

---

### 💡 Important

A research gap does **not** always mean that nobody has ever studied the topic.

More often, it means that:

**Existing Research**

↓

**Something remains unclear, limited, inconsistent, or unexplored**

↓

**Opportunity for New Research**

Finding this opportunity is the skill we will develop throughout this chapter.

## 🔎 Where Do Research Gaps Come From?

Research gaps are rarely discovered by simply searching for the words *"research gap"*.

They are usually found by **comparing existing research carefully**.

When reading papers, pay attention to places where researchers mention limitations, unanswered questions, inconsistent findings, or opportunities for future work.

---

### ⚠️ 1. Limitations

Authors often explicitly mention what their study could not address.

Look for phrases such as:

- "One limitation of this study..."
- "This study was limited by..."
- "Our approach does not..."
- "Further investigation is required..."

💡 These statements can point directly toward possible research gaps.

---

### 🚀 2. Future Work

Research papers often end by suggesting what could be investigated next.

For example:

> "Future work could evaluate the proposed method on larger and more diverse datasets."

This suggests a possible gap:

**Current Research**

→ Tested on limited datasets

**Possible Gap**

→ Performance on larger and more diverse datasets is unclear

---

### 🔄 3. Contradictory Results

Sometimes researchers studying the same question reach different conclusions.

For example:

**Paper A:** Method X improves model performance.

**Paper B:** Method X provides little improvement.

This disagreement raises a new question:

> **Why are the findings different?**

Investigating the reason behind conflicting results can lead to a strong research question.

---

### 📊 4. Limited Data

A research area may have been studied, but only using a small or restricted dataset.

Ask:

- Is the dataset large enough?
- Does it represent the target population?
- Is it collected from only one source?
- Are important categories missing?

A limitation in the data can create an opportunity for further research.

---

### 🧪 5. Methodological Limitations

A study may use one particular methodology while leaving other approaches unexplored.

For example:

**Existing Research**

→ Logistic Regression used for prediction.

**Possible Gap**

→ How would tree-based models or deep learning approaches compare under the same experimental conditions?

---

### 🌍 6. Context or Population

A method may work well in one environment but remain untested in another.

For example:

**Existing Research**

→ Model evaluated using data from one country.

**Possible Gap**

→ Does the model generalize to data from another population or geographic region?

---

## 🧠 The Key Pattern

When reading papers, look for:

**What has been studied?**

↓

**What has not been studied enough?**

↓

**Why does that matter?**

↓

**What question could investigate it?**

↓

🎯 **Potential Research Gap**

---

### 💡 Researcher's Mindset

Don't read a paper only to understand what the authors discovered.

Read it with questions like:

> "What did they leave out?"

> "What assumptions did they make?"

> "Where does their method stop working?"

> "What happens if I change this?"

> "Do other papers agree with these findings?"

These questions turn **reading literature into research thinking**.

## 📋 Research Gap Identification Framework

Finding a research gap becomes easier when you use a consistent process.

Instead of reading papers passively, analyze them using the following framework.

---

### 1️⃣ Identify the Research Problem

First, understand what the paper is trying to solve.

Ask:

> ❓ What problem are the researchers investigating?

Write it down in one or two sentences.

---

### 2️⃣ Identify What the Researchers Did

Understand the approach used in the study.

Look for:

- 🧠 Models or algorithms
- 📂 Dataset
- ⚙️ Methodology
- 📏 Evaluation metrics
- 🧪 Experimental setup

---

### 3️⃣ Identify What They Found

Record the main findings.

Ask:

> 📊 What did the experiments actually show?

Don't rely only on the abstract. Check the results and conclusions as well.

---

### 4️⃣ Identify the Limitations

Now look for weaknesses or boundaries in the study.

Ask:

- ⚠️ What could not be tested?
- ⚠️ What assumptions were made?
- ⚠️ Was the dataset limited?
- ⚠️ Was the experiment performed in only one setting?
- ⚠️ Were some methods or variables excluded?

---

### 5️⃣ Look at Future Work

Check what the authors themselves suggest investigating next.

This can help reveal potential research directions, but authors' future-work suggestions may be broad, resource-dependent, or already addressed by later studies.

> **A suggested future-work direction is a lead to investigate, not proof that a research gap still exists.**

Check newer literature and evaluate the direction for evidence, importance, novelty, and feasibility.

---

### 6️⃣ Compare With Other Papers

One paper rarely gives you the complete picture.

Compare multiple studies. When comparing their findings, account for differences in datasets, populations, data splits, metrics, and experimental settings. Results that appear contradictory may not be directly comparable unless these differences are considered.

| Paper | Method | Dataset | Main Finding | Limitation |
|---|---|---|---|---|
| Paper A | Method A | Dataset A | Finding A | Limitation A |
| Paper B | Method B | Dataset B | Finding B | Limitation B |
| Paper C | Method C | Dataset C | Finding C | Limitation C |

Now look for patterns.

🔎 **What is missing across multiple papers?**

---

### 7️⃣ Turn the Gap Into a Question

A gap becomes useful when you can turn it into a researchable question.

For example:

**Observation:**

Most studies use relatively small datasets.

↓

**Gap:**

The performance of the methods on larger and more diverse datasets is unclear.

↓

**Research Question:**

> How does model performance change when trained and evaluated on a larger and more diverse dataset?

---

## 🧠 The Framework

```text
Research Problem
       ↓
Methodology
       ↓
Findings
       ↓
Limitations
       ↓
Compare Multiple Papers
       ↓
Identify What Is Missing
       ↓
Research Gap
       ↓
Research Question
```

### 💡 Remember

A research gap should not be created just because something hasn't been studied.

A meaningful gap should answer:

**What is missing?**

**Why does it matter?**

**Can it be investigated?**

**Could the investigation contribute something useful?**
## 🔬 Example: From Papers to a Research Gap

Let's see how a research gap can emerge when we compare multiple studies.

Imagine we are interested in:

> **Machine Learning for Diabetes Prediction**

After reading several papers, we might organize our observations like this:

| Paper | Approach | Dataset | Finding | Limitation |
|---|---|---|---|---|
| Paper A | Logistic Regression | Dataset A | Good baseline performance | Limited feature set |
| Paper B | Random Forest | Dataset B | Improved performance | Small dataset |
| Paper C | XGBoost | Dataset C | Strong predictive performance | Limited external validation |

At first, these papers appear to solve the problem successfully.

But looking across them reveals a pattern:

### 🔎 What is missing?

- Different datasets are being used.
- Feature sets are not consistent.
- Most studies evaluate performance within their own dataset.
- External validation is limited.

This leads us to a potential research gap:

> **The generalizability of diabetes prediction models across different datasets and populations may warrant further investigation.**

This is still only a candidate gap in the illustrative example. A real claim that the topic is insufficiently explored would require a documented search of actual literature, including newer studies that may already address it.

---

## 🎯 From Gap to Research Question

Now we can turn the gap into a research question:

> **How well do commonly used machine learning models generalize across different diabetes datasets and populations?**

This is much stronger than simply asking:

> "Which machine learning model is best for diabetes prediction?"

The second question only compares models.

The first question investigates a **specific limitation in existing research**.

---

## 🧠 What Just Happened?

We followed this process:

```text
Read Multiple Papers
        ↓
Record Their Methods & Findings
        ↓
Identify Limitations
        ↓
Compare the Studies
        ↓
Notice a Pattern
        ↓
Identify the Gap
        ↓
Formulate a Research Question
```

### 💡 Important Note

This example is **illustrative**.

The papers and findings shown above are simplified to demonstrate the reasoning process. They should not be treated as an actual literature review or as evidence about diabetes prediction research.

In a real research project, every finding would need to be supported by actual papers and properly recorded citations.

---
### 🧠 Strong vs. Weak Research Gaps

Not every missing piece of information is a meaningful research gap.

A researcher must learn to distinguish between a gap that offers a valuable research opportunity and one that is too vague, insignificant, or difficult to investigate.

### 1️⃣ What Makes a Research Gap Strong?

A strong research gap should have these characteristics:

- **Specific:** Clearly identifies what is missing.
- **Relevant:** Addresses a problem that matters in the research field.
- **Evidence-based:** Supported by findings or limitations from existing studies.
- **Researchable:** Can be investigated using available methods, data, and resources.
- **Novel:** Offers a meaningful direction that has not already been adequately addressed.
- **Connected:** Builds logically on previous research rather than appearing unrelated to it.

### 2️⃣ Weak vs. Strong Research Gaps

Let's compare some examples.

| Weak Research Gap | Stronger Research Gap |
|---|---|
| Nobody has studied AI in healthcare. | Existing studies explore AI-based diagnosis, but evidence on its generalizability across different hospital settings remains limited. |
| Deep learning is not used enough. | Comparative evaluation of lightweight deep learning models under limited computational resources remains insufficiently explored. |
| More research is needed on diabetes. | The external validity of diabetes prediction models across datasets with different demographic distributions remains unclear. |
| Existing models are not perfect. | Current studies report strong internal performance, but their robustness under changes in data distribution has not been sufficiently evaluated. |

Notice the difference?

A weak gap makes a broad statement. A strong gap identifies **what is missing, where it is missing, and why investigating it could matter.**

### 3️⃣ How to Strengthen a Research Gap

Use this simple transformation:

**Step 1 — Start with a Broad Observation**

Existing research uses machine learning for disease prediction.

**Step 2 — Identify What Is Missing**

Most studies evaluate their models using individual datasets.

**Step 3 — Explain Why It Matters**

High performance on one dataset does not necessarily guarantee good performance on another.

**Step 4 — Formulate a Stronger Gap**

> The generalizability of machine learning-based disease prediction models across datasets with different characteristics remains insufficiently evaluated.

**Step 5 — Identify a Possible Investigation**

Compare commonly used models across multiple datasets using consistent evaluation procedures.

### 4️⃣ Quick Researcher Checklist

Before accepting a potential research gap, ask:

- [ ] Is the gap clearly defined?
- [ ] Can I support it using actual research papers?
- [ ] Does it address an important problem?
- [ ] Is it genuinely underexplored?
- [ ] Can I investigate it with available data and resources?
- [ ] Could the findings contribute something useful?

### 💡 Remember

A research gap is not strong simply because something has not been done.

It is strong when there is a convincing reason why it should be investigated.
---

## 🔍 Research Gap Validation

Identifying a potential research gap is only the first step. Before starting a project, we must verify whether the gap is genuine, relevant, and researchable.

### 1️⃣ Validate Existing Literature

- Search for recent research papers.
- Check whether the same problem has already been investigated.
- Review related studies and systematic reviews.
- Check whether newer research has addressed previously reported limitations.

### 2️⃣ Evaluate the Gap

| Criteria | What to Check |
|---|---|
| Evidence | Is the gap supported by actual research papers and a documented search process? |
| Relevance | Does it address a meaningful problem? |
| Novelty | Has it already been adequately explored, including in newer papers? |
| Comparability | Are the studies being compared similar enough in datasets, populations, metrics, and experimental settings to support the claimed gap? |
| Feasibility | Can it be investigated with available resources? |
| Contribution | Could the research add something useful? |

### 3️⃣ Final Validation Checklist

- [ ] Reviewed relevant and recent literature.
- [ ] Found evidence supporting the gap.
- [ ] Checked whether it has already been addressed.
- [ ] Identified why the problem matters.
- [ ] Confirmed that the investigation is feasible.
- [ ] Identified a possible research contribution.

### 💡 Remember

A research gap should be supported by evidence, not assumptions.

**Finding something unexplored is not enough. You must establish why it matters and what investigating it could contribute.**

---

## ❌ Common Mistakes in Identifying Research Gaps

While identifying research gaps, beginners often make these mistakes:

1. **Relying on a Single Paper:** One paper cannot represent the entire research landscape.
2. **Ignoring Recent Research:** A gap mentioned in an older paper may already have been addressed.
3. **Confusing Limitations with Gaps:** Not every limitation creates a meaningful research opportunity.
4. **Making Unsupported Claims:** Never claim that something has never been studied without checking existing literature.
5. **Choosing Overly Broad Topics:** A gap should be specific enough to investigate.
6. **Ignoring Feasibility:** An interesting research idea must also be practical to execute.
7. **Focusing Only on Novelty:** A new idea is not automatically valuable unless it addresses a meaningful problem.

### 💡 Research Tip

Don't rush to claim that you have discovered a research gap.

**Read, compare, question, validate, and then conclude.**

---

## 🎯 Practical Challenge: Find Your Own Research Gap

Choose a machine learning research topic that interests you.

Complete the following activity:

1. Select a research topic.
2. Find at least 3 related research papers.
3. Record their methodologies, datasets, findings, and limitations.
4. Compare the papers and identify common patterns.
5. Identify something that remains unexplored or insufficiently investigated.
6. Formulate a potential research gap.
7. Convert it into a clear research question.

### 📝 Your Final Output

By completing this challenge, you should have:

- A selected research topic.
- A comparison of at least 3 research papers.
- One evidence-supported potential research gap.
- One research question based on that gap.

### 💡 Challenge Reminder

Don't invent a gap just to complete the activity. Your gap should emerge from the evidence you find in actual research papers. Keep a record of the search terms, sources, and date searched so that your claim can be checked and updated as new research appears.

---

## ✅ Key Takeaways

By completing this chapter, you learned:

- What research gaps are and why they matter.
- Different types and sources of research gaps.
- How to identify gaps by comparing multiple research papers.
- The difference between a limitation, research gap, and research question.
- How to distinguish strong research gaps from weak ones.
- How to validate a potential gap before starting a project.

### 🧠 The Researcher's Mindset

**Don't just ask what existing research has discovered. Ask what remains unanswered and why it matters.**

Identifying a research gap is the starting point for meaningful research.
---

## 📚 References & Further Reading

Explore these resources to understand research gaps and literature analysis in greater depth.

1. **Lingard, L. (2018).** *Writing an effective literature review: Part I: Mapping the gap.* Perspectives on Medical Education.
   - [Read the article](https://pmc.ncbi.nlm.nih.gov/articles/PMC5807267/)

2. **University of Chicago Library.** *Identifying the Research Gap.*
   - [Read the guide](https://guides.lib.uchicago.edu/litreviews/researchgap)

3. **Imperial College London.** *Finding Research Gaps.*
   - [Read the guide](https://library-guides.imperial.ac.uk/literature-review/finding-research-gaps)

4. **AHRQ (2013).** *Framework for Determining Research Gaps During Systematic Review: Evaluation.*
   - [Read the report](https://www.ncbi.nlm.nih.gov/books/NBK126702/)

5. **National University.** *Literature Gap and Future Research.*
   - [Read the guide](https://resources.nu.edu/researchprocess/literaturegap)

6. **The Science of Literature Reviews (2023).** *Searching, Identifying, Selecting, and Synthesising.*
   - [Read the article](https://www.mdpi.com/2304-6775/11/1/2)
  ---

  ## 🚀 Continue the Journey

Congratulations on completing **Day 7: Identifying Research Gaps!** 🎉

You now know how to move beyond reading research papers and start thinking like a researcher.

### ⏭️ Coming Up Next: Phase 2 — Experimental Design (Coming Soon)

A good research idea needs the right data.

In the next chapter, we'll explore:

- How to find datasets for machine learning research.
- How to evaluate dataset quality and suitability.
- Understanding dataset size, balance, and limitations.
- Selecting datasets that align with research objectives.

**Previous:** [Day 6 — Reading Research Papers](../Day-06-Reading-Research-Papers/README.md)

**Next:** [Phase 2 — Experimental Design (Coming Soon)](../../README.md)

---

⭐ Keep reading. Keep questioning. Keep researching.
