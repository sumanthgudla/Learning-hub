## **3. Recall**

### **1. What is Recall?**

Recall measures how many of the actual positive cases a model successfully identifies.

In simple terms:

**Out of all the genuinely positive cases, how many did the model correctly identify?**

In LLM evaluation, recall is commonly used in classification, information extraction, and RAG retrieval.

### **2. Formula**

\\[ Recall = \frac{TP}{TP+FN} \\]

Where:

- **TP (True Positive):** Correctly identified positive cases.
- **FN (False Negative):** Positive cases that the model failed to identify.

### **3. Example**

Imagine an email spam detection system.

Out of 100 emails:

- Actual spam emails: 20
- Correctly identified as spam: 15
- Missed spam emails: 5

\\[ Recall = \frac{15}{15+5}=0.75 \\]

**Visual representation**

# **15**

**True Positives**

Spam correctly identified

# **5**

**False Negatives**

Spam emails missed

# **75%**

**Recall**

15 identified out of 20 actual spam emails.

### **4. How is Recall used in LLM applications?**

Consider a RAG chatbot retrieving documents from a knowledge base.

The knowledge base contains 10 relevant documents for a particular question.

The retrieval system retrieves only 6 of them.

- Total relevant documents: 10
- Relevant documents retrieved: 6
- Relevant documents missed: 4

\\[ Recall = \frac{6}{10}=60\\% \\]

This means the retrieval system successfully found 60% of all relevant documents.

### **5. When is Recall important?**

Recall is important when missing relevant information is costly.

Examples:

- **RAG:** Avoid missing important documents.
- **Medical AI:** Avoid missing patients who may have a disease.
- **Fraud detection:** Identify as many fraudulent transactions as possible.
- **Information extraction:** Extract all relevant entities or facts from a document.

### **6. Precision vs Recall**

This is a very important interview comparison.

| Precision                                | Recall                                    |
| ---------------------------------------- | ----------------------------------------- |
| How many retrieved results are relevant? | How many relevant results were retrieved? |
| Focuses on false positives               | Focuses on false negatives                |
| Avoid irrelevant results                 | Avoid missing relevant results            |
| TP / (TP + FP)                           | TP / (TP + FN)                            |

**Easy way to remember**

Precision

Are my selected results correct?

Recall

Did I find all the correct results?

### **7. Interview perspective**

**Q: What is Recall in LLM evaluation?**

Recall measures the proportion of actual relevant results that the model successfully identifies. In RAG, it measures how many of the relevant documents available in the knowledge base are retrieved by the retrieval system.

**Q: What is more important in RAG, Precision or Recall?**

Both are important. High recall ensures important information is not missed, while high precision ensures irrelevant information is not retrieved. The balance depends on the application.

**Remember:**

- Recall = Coverage of relevant results.
- High recall = Fewer false negatives.
- Important for RAG retrieval and information extraction.

Completed: 3/15

**Next topic: F1 Score**. Type **next** to continue.