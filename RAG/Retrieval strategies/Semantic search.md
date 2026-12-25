# **5. Retrieval Strategies**

We'll learn these **one by one**, following the same approach as the previous topics: simple explanation, practical examples, how it works internally, RAG use cases, and interview points.

## **1. Semantic Search**

### **1. What is Semantic Search?**

Semantic search is a search technique that finds information based on the **meaning and intent of a query rather than matching exact words.**

In simple terms:

It understands what the user is trying to ask, even when the exact words used in the document are different.

### **2. Why do we need Semantic Search?**

Imagine you have the following documents in your knowledge base:

**Document 1**

"Employees can take up to 20 days of paid leave annually."

**Document 2**

"The company provides medical insurance to all full-time employees."

**Document 3**

"Employees can work remotely for two days every week."

Now, the user asks:

**"How many vacation days can I take?"**

Notice the difference:

- User says: Vacation days
- Document says: Paid leave

A traditional keyword search might struggle because the exact words don't match.

But semantic search understands that:

- Vacation = Leave
- Vacation days = Paid leave days

Therefore, it retrieves Document 1.

### **3. How does Semantic Search work internally?**

Semantic search primarily uses **embedding models and vector similarity search**.

Let's understand the complete flow.

**Step 1: User Query**

"How many vacation days can I take?"

**Step 2: Embedding Model**

Converts the query into a numerical vector.

**Step 3: Vector Database**

Searches for semantically similar document vectors.

**Step 4: Similarity Calculation**

Calculates similarity using cosine similarity, dot product, etc.

**Step 5: Retrieve Relevant Documents**

Retrieves the document about paid leave.

### **4. Practical example**

Suppose your vector database contains these documents:

| Document | Content                  |
| -------- | ------------------------ |
| D1       | Paid leave policy        |
| D2       | Medical insurance policy |
| D3       | Remote working policy    |

User query:

"Can I work from home?"

The embedding model converts the query into a vector.

The database compares it with document vectors.

Illustrative similarity scores:

| Document         | Similarity |
| ---------------- | ---------- |
| D1 – Paid leave  | 0.32       |
| D2 – Insurance   | 0.21       |
| D3 – Remote work | **0.91**   |

D3 gets the highest similarity score, so it is retrieved.

These scores are illustrative, not actual embedding-model outputs.

### **5. Semantic Search in RAG**

In a typical RAG application:

1. Documents are loaded.
2. Documents are split into chunks.
3. An embedding model converts chunks into vectors.
4. Vectors are stored in a vector database.
5. The user query is converted into a vector.
6. Similarity search retrieves relevant chunks.
7. Retrieved chunks are passed to the LLM as context.
8. LLM generates the answer.

### **6. Advantages**

- Understands meaning and intent.
- Finds relevant information despite different wording.
- Handles synonyms.
- Useful for natural-language queries.
- Works well with conversational questions.

### **7. Limitations**

- May struggle with exact keyword matching.
- Can miss product IDs, names, or technical identifiers.
- Depends heavily on embedding model quality.
- Similar meanings don't always imply the same factual information.

For example:

Searching for `ERR_CONNECTION_RESET` may work better with keyword search than semantic search.

### **8. Interview questions**

**Q1. What is semantic search?**

Semantic search retrieves information based on meaning rather than exact keyword matching, typically using embeddings and vector similarity.

**Q2. What technologies are used in semantic search?**

- Embedding models
- Vector databases
- Cosine similarity
- ANN indexing

**Q3. Does semantic search require a vector database?**

Not necessarily. It requires vector representations and similarity comparison. A vector database is commonly used to store and efficiently search those vectors.

**Q4. What is the difference between semantic search and keyword search?**

Semantic search focuses on meaning, while keyword search focuses on matching words or terms.

Concept 1 completed

**Next topic: Keyword Search**

We'll understand how traditional keyword-based retrieval works and why it is different from semantic search.