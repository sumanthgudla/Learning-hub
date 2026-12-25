## **4. F1 Score**

### **1. What is F1 Score?**

F1 Score is a metric that combines **Precision and Recall** into a single score.

It calculates the harmonic mean of Precision and Recall.

In simple terms:

- Precision checks whether the selected results are correct.
- Recall checks whether the model finds all relevant results.
- F1 Score balances both.

### **2. Formula**

\\[ F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall} \\]

### **3. Example**

Suppose a RAG retrieval system has:

- Precision = 80%
- Recall = 60%

Then:

\\[ F1 = 2 \times \frac{0.8 \times 0.6}{0.8+0.6} \\]

\\[ F1 = \frac{0.96}{1.4}=0.686 \\]

**F1 Score calculation**

# **80%**

Precision

# **60%**

Recall

# **68.6%**

F1 Score

The F1 score is lower than the arithmetic average (70%) because it uses the harmonic mean.

### **4. Why do we need F1 Score?**

Consider two RAG systems:

| Metric    | System A | System B |
| --------- | -------- | -------- |
| Precision | 90%      | 70%      |
| Recall    | 50%      | 70%      |
| F1 Score  | 64.3%    | 70%      |

System A retrieves highly relevant documents but misses many relevant documents.

System B balances precision and recall better.

Therefore, System B has a higher F1 Score.

### **5. When is F1 Score used in LLM applications?**

- RAG retrieval evaluation.
- Text classification.
- Named Entity Recognition (NER).
- Intent classification.
- Information extraction.
- Spam detection.

For example, in a RAG application, F1 Score helps evaluate whether the retrieval system finds relevant documents without introducing too many irrelevant documents.

### **6. Types of F1 Score**

You may encounter these terms in interviews:

| Type        | Meaning                                                                  |
| ----------- | ------------------------------------------------------------------------ |
| Micro F1    | Calculates overall TP, FP and FN across all classes                      |
| Macro F1    | Calculates F1 for each class and takes their average                     |
| Weighted F1 | Takes the average weighted by the number of actual samples in each class |

### **7. Interview perspective**

**Q: Why do we use F1 Score instead of Accuracy?**

Accuracy measures overall correctness, but it can be misleading when datasets are imbalanced. F1 Score balances Precision and Recall, making it useful when both false positives and false negatives matter.

**Q: Can F1 Score be high when Accuracy is low?**

Yes. They measure different aspects of performance, and their relationship depends on class distribution and prediction behavior.

**Remember:**

- F1 = Balance between Precision and Recall.
- Harmonic mean, not arithmetic mean.
- Range: 0 to 1.
- Higher F1 generally indicates a better balance.

Completed: 4/15

**Next topic: Exact Match (EM)**. Type **next** to continue.