## **11. Cosine Similarity**

### **1. What is Cosine Similarity?**

Cosine Similarity is a mathematical method used to measure how similar two vectors are by calculating the cosine of the angle between them.

In LLM applications, it is commonly used to compare text embeddings to determine how similar two pieces of text are in meaning.

In simple terms:

**Cosine Similarity checks how close two text embeddings are based on their direction.**

### **2. Why do we need Cosine Similarity?**

LLMs and embedding models convert text into numerical vectors.

For example:

- Sentence 1: "I love programming."
- Sentence 2: "I enjoy coding."

An embedding model converts these sentences into numerical vectors.

Cosine Similarity compares those vectors to determine how similar their meanings are.

### **3. How does it work?**

Imagine two vectors:

- Vector A represents the reference answer.
- Vector B represents the generated answer.

Cosine Similarity calculates the angle between them.

**Understanding vector direction**

Illustration: two vectors pointing in similar directions have a small angle and high cosine similarity.

- Small angle → High similarity.
- 90-degree angle → Zero similarity.
- 180-degree angle → Negative similarity.

### **4. Formula**

\\[ Cosine(A,B)= \frac{A\cdot B}{\\|A\\|\times\\|B\\|} \\]

Where:

- \\(A\\) = First vector.
- \\(B\\) = Second vector.
- \\(A\cdot B\\) = Dot product.
- \\(\\|A\\|\\) and \\(\\|B\\|\\) = Vector magnitudes (lengths).

### **5. Numerical Example**

Suppose we have two embedding vectors:

\\[ A=[1,2] \\]

\\[ B=[2,1] \\]

Step 1: Calculate dot product.

\\[ A\cdot B=(1\times2)+(2\times1)=4 \\]

Step 2: Calculate vector magnitudes.

\\[ \\|A\\|=\sqrt{1^2+2^2}=\sqrt5 \\]

\\[ \\|B\\|=\sqrt{2^2+1^2}=\sqrt5 \\]

Step 3: Calculate cosine similarity.

\\[ =\frac{4}{\sqrt5\times\sqrt5} =\frac45=0.8 \\]

Cosine Similarity = 0.8

### **6. Cosine Similarity score interpretation**

For normalized or commonly used embedding vectors:

| Score       | Interpretation                  |
| ----------- | ------------------------------- |
| Close to +1 | Very similar direction          |
| Close to 0  | Nearly perpendicular directions |
| Close to -1 | Opposite directions             |

Note: Actual score distributions depend on the embedding model and dataset. A score of 0.8 does not universally mean 80% semantic similarity.

### **7. How is Cosine Similarity used in RAG?**

This is particularly important for your GenAI interviews.

Imagine a RAG application:

**User query:** "How can I reset my password?"

Your vector database contains:

| Stored document                  | Similarity score |
| -------------------------------- | ---------------- |
| Steps to change account password | 0.92             |
| Password recovery instructions   | 0.88             |
| Employee leave policy            | 0.21             |
| Office working hours             | 0.12             |

The retrieval system ranks documents based on similarity and retrieves the most relevant documents.

This is called **similarity-based retrieval**.

### **8. Cosine Similarity vs Semantic Similarity**

| Cosine Similarity          | Semantic Similarity                  |
| -------------------------- | ------------------------------------ |
| Mathematical metric        | Broader concept                      |
| Compares vectors           | Compares meaning                     |
| Often uses embeddings      | Can use embeddings or other methods  |
| Produces a numerical score | Can use different scoring approaches |

**Important:** Cosine Similarity is one common way to calculate Semantic Similarity. They are not interchangeable terms.

### **9. Interview perspective**

**Q: What is Cosine Similarity, and where is it used in RAG?**

Cosine Similarity measures the angle between two embedding vectors. In RAG, we convert user queries and documents into embeddings and calculate cosine similarity to identify documents that are semantically close to the query. The most relevant documents are then retrieved and passed to the LLM as context.

**Q: Why use Cosine Similarity instead of Euclidean Distance?**

Cosine Similarity focuses on vector direction rather than magnitude. This is useful when the direction of embeddings represents semantic information. However, the best metric depends on the embedding model and its training objective.

### **10. Remember**

- Cosine Similarity = Measures vector directional similarity.
- Uses embedding vectors.
- Commonly used in vector databases.
- Higher positive score generally indicates greater similarity.
- Used in semantic search and RAG retrieval.

Completed: 11/15

**Next topic: Perplexity.** Type **next** to continue.