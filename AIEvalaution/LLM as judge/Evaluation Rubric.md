## **4. Evaluation Rubrics**

An **Evaluation Rubric** is a predefined set of rules, guidelines, and criteria that tells the Judge LLM how to evaluate an AI-generated response.

In simple words, a rubric defines **what to evaluate and how to evaluate it**.

### **1. Why do we need Evaluation Rubrics?**

Without a rubric, the Judge LLM might evaluate responses based on its own interpretation.

For example, one response might be evaluated based on accuracy, while another might be evaluated based on writing style.

Rubrics help us:

- Standardize evaluation.
- Reduce subjective judgments.
- Maintain consistency.
- Define clear evaluation expectations.
- Compare responses fairly.

### **2. Example**

Suppose you have a RAG chatbot answering questions using company documents.

**User question:**

"What is the company's annual leave policy?"

**Retrieved context:**

"Employees receive 20 annual leaves per year."

**Generated answer:**

"Employees receive 20 annual leaves every year."

Now, we define an evaluation rubric.

**Example Evaluation Rubric**

**Accuracy**

Does the answer provide factually correct information?

5 = Completely correct

1 = Completely incorrect

**Faithfulness**

Is the answer supported by the retrieved context?

5 = Fully supported

1 = Contradicts the context

**Relevance**

Does the answer directly address the user's question?

5 = Directly relevant

1 = Completely irrelevant

**Completeness**

Does the answer include all required information?

5 = Fully complete

1 = Missing important information

The Judge LLM uses these instructions to evaluate the generated answer.

### **3. What does an Evaluation Rubric contain?**

A good rubric generally contains:

| Component               | Meaning                     |
| ----------------------- | --------------------------- |
| Evaluation criteria     | What to evaluate            |
| Scoring scale           | 1–5 or 0–10                 |
| Score definitions       | Meaning of each score       |
| Evaluation instructions | How to judge                |
| Examples                | Sample good and bad answers |
| Output format           | JSON or structured response |

### **4. Rubric vs Evaluation Criteria**

These two terms are related but different.

- **Evaluation Criteria:** What you want to evaluate.
- **Evaluation Rubric:** Detailed rules explaining how to evaluate those criteria.

Example:

- Criterion: Faithfulness.
- Rubric: Give 5 if every factual claim is supported by the context, 3 if some claims are unsupported, and 1 if the answer substantially contradicts the context.

### **5. Practical Example: Judge Prompt**

You can provide the following instructions to a Judge LLM:

```
You are an expert evaluator.

Evaluate the generated answer using the
following criteria:

1. Accuracy
2. Faithfulness
3. Relevance
4. Completeness

Use a score from 1 to 5.

Scoring:
5 = Excellent
4 = Good
3 = Average
2 = Poor
1 = Very Poor

Provide:
- Individual scores
- Explanation for each score
- Overall assessment

Return the result in JSON format.
```

This is an example of incorporating an evaluation rubric into a judge prompt.

### **6. Interview-ready answer**

An Evaluation Rubric is a predefined set of evaluation criteria, scoring guidelines, and instructions used by a Judge LLM to assess generated responses consistently. For example, in a RAG application, we can define rubrics for accuracy, faithfulness, relevance, and completeness with a scoring scale from 1 to 5.

**Next topic: Scoring Criteria.**