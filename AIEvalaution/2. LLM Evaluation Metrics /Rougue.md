## **6. ROUGE Score**

### **1. What is ROUGE?**

ROUGE stands for **Recall-Oriented Understudy for Gisting Evaluation**.

It is a metric used to evaluate generated text by comparing it against a reference (ground-truth) text.

It primarily measures how much important content from the reference answer is present in the generated answer.

In simple terms:

**ROUGE checks how much of the reference text the LLM has covered in its generated response.**

It is commonly used for:

- Text summarization.
- Document summarization.
- News summarization.
- Question-answering evaluation.

### **2. How does ROUGE work?**

Suppose you ask an LLM to summarize a document.

**Reference summary (expected):**

"AI improves healthcare through early disease detection."

**LLM-generated summary:**

"AI helps healthcare with early disease detection."

ROUGE compares the words or sequences of words shared between these two sentences.

**Text comparison**

REFERENCE SUMMARY

AI improves healthcare through early disease detection.

GENERATED SUMMARY

AI helps healthcare with early disease detection.

Common words

AI

healthcare

early

disease

detection

The shared words contribute to the ROUGE score.

### **3. Types of ROUGE**

This is important for interviews. There are three commonly discussed variants.

**A. ROUGE-1**

Measures the overlap of individual words (unigrams).

Example:

- Reference: "AI improves healthcare"
- Generated: "AI helps healthcare"

Common words: AI, healthcare.

**B. ROUGE-2**

Measures the overlap of consecutive two-word sequences (bigrams).

Example:

- Reference: "AI improves healthcare"
- Generated: "AI improves education"

Bigrams:

| Reference           | Generated          |
| ------------------- | ------------------ |
| AI improves         | AI improves        |
| improves healthcare | improves education |

One bigram matches.

**C. ROUGE-L**

Measures the Longest Common Subsequence (LCS) between two sentences.

Unlike ROUGE-1 and ROUGE-2, it considers the longest sequence of words appearing in both texts in the same order, even if they are not adjacent.

### **4. ROUGE Formula**

A commonly used variant is ROUGE-N recall:

\\[ ROUGE\text{-}N = \frac{\text{Matching N-grams}} {\text{Total N-grams in Reference}} \\]

For example, if 4 out of 5 reference unigrams match:

\\[ ROUGE\text{-}1 = \frac{4}{5}=0.8 \\]

This is ROUGE-N recall. Implementations may also report precision and F1 variants.

### **5. How is ROUGE used in LLM applications?**

Imagine building an AI application that summarizes pharmaceutical research documents.

You have:

- Original document.
- Human-written reference summary.
- LLM-generated summary.

You compare the generated summary against the human-written summary using ROUGE.

This helps determine whether the LLM preserves important information from the original summary.

### **6. ROUGE vs Exact Match**

| Exact Match                  | ROUGE                      |
| ---------------------------- | -------------------------- |
| Checks exact answer matching | Checks text overlap        |
| Strict comparison            | Allows partial overlap     |
| Mostly short answers         | Mostly generated summaries |
| Usually binary               | Produces numerical scores  |

### **7. Limitations of ROUGE**

- Does not fully understand semantic meaning.
- Different wording can reduce the score despite correct meaning.
- A high score doesn't guarantee factual correctness.
- Does not independently detect hallucinations.

### **8. Interview perspective**

**Q: What is ROUGE in LLM evaluation?**

ROUGE is a text-overlap metric used to evaluate generated text against reference text. It is commonly used in summarization tasks. ROUGE-1 measures unigram overlap, ROUGE-2 measures bigram overlap, and ROUGE-L measures the longest common subsequence.

**Q: ROUGE vs BLEU?**

ROUGE is traditionally recall-oriented and commonly used for summarization, whereas BLEU is traditionally precision-oriented and commonly used for machine translation.

**Remember:**

- ROUGE = Reference text overlap.
- ROUGE-1 = Individual words.
- ROUGE-2 = Two consecutive words.
- ROUGE-L = Longest common subsequence.
- Commonly used for summarization.

Completed: 6/15

**Next topic: BLEU Score**. Type **next** to continue.