## **10. Semantic Similarity**

### **1. What is Semantic Similarity?**

Semantic Similarity measures how closely two pieces of text match in **meaning**, rather than comparing their exact words.

In simple terms:

**It checks whether two sentences mean the same thing, even if they use different words.**

This is particularly important in LLM evaluation because LLMs often generate correct answers using different wording.

### **2. How does it work?**

Consider these sentences:

- Reference: "The employee can work from home."
- LLM output: "The employee is allowed to work remotely."

The words are different, but the meaning is almost identical.

A traditional Exact Match metric would consider them different.

Semantic Similarity would recognize that their meanings are very close.

**Semantic comparison**

REFERENCE ANSWER

The employee can work from home.

GENERATED ANSWER

The employee is allowed to work remotely.

**Meaning similarity**

High

Different words, similar meaning.

### **3. How is Semantic Similarity calculated?**

Typically, we use an embedding model.

The process:

1. Take the reference answer.
2. Take the LLM-generated answer.
3. Convert both sentences into numerical vectors using an embedding model.
4. Compare the vectors using a similarity metric such as Cosine Similarity.
5. Obtain a similarity score.

**Semantic Similarity workflow**

Reference answer

Generated answer

**Embedding Model**

Converts text into numerical vectors

**Similarity Calculation**

Compares the two vectors

**Similarity Score**

# **0.92**

Illustrative high similarity score

### **4. Example in RAG Evaluation**

Suppose you build a RAG chatbot for company policies.

**Question:** How many annual leave days does an employee get?

- Expected answer: Employees receive 20 days of annual leave.
- LLM answer: Staff members are entitled to 20 days of yearly vacation.

The wording is different, but the meaning is similar.

Semantic Similarity helps identify that the LLM has produced a semantically similar answer.

### **5. Semantic Similarity vs Exact Match vs ROUGE**

| Metric              | What it checks        |
| ------------------- | --------------------- |
| Exact Match         | Exact text matching   |
| ROUGE               | Word/sequence overlap |
| Semantic Similarity | Meaning similarity    |

Example:

Reference: "The car is fast."

Generated: "The vehicle is quick."

- Exact Match: Low / no match.
- ROUGE: Low word overlap.
- Semantic Similarity: High similarity.

### **6. Limitations**

- Similar meaning does not guarantee factual correctness.
- Opposite statements can sometimes have high similarity.
- Scores depend on the embedding model.
- Similarity thresholds need to be selected carefully.
- Important numerical or contextual differences can be overlooked.

For example:

- "The employee receives 20 days of leave."
- "The employee receives 30 days of leave."

These sentences are semantically similar in structure, but the actual facts differ.

### **7. Interview perspective**

**Q: How do you evaluate semantic similarity in LLM applications?**

I convert the reference answer and generated answer into embeddings using an embedding model. Then I calculate their similarity, commonly using cosine similarity. A higher score indicates that the two answers are semantically closer. However, I combine this with factual correctness checks because semantic similarity alone cannot detect every factual error.

**Remember:**

- Semantic Similarity = Meaning comparison.
- Uses embeddings.
- Commonly uses cosine similarity.
- Useful for RAG and open-ended answer evaluation.
- Does not guarantee factual correctness.

Completed: Semantic Similarity

**Next topic: Cosine Similarity.** Type **next** to continue.