## **5. Scoring Criteria**

**Scoring Criteria** define how a Judge LLM assigns numerical scores to an AI-generated response based on predefined evaluation dimensions.

In simple words, scoring criteria explain **how good or bad an answer is and what score it deserves.**

### **1. Why do we need Scoring Criteria?**

Suppose a RAG application generates 1,000 answers.

Instead of simply saying whether each answer is good or bad, we assign numerical scores.

This helps us:

- Measure response quality.
- Compare different LLM models.
- Identify weak areas.
- Track quality improvements.
- Set acceptance thresholds.

### **2. Common Scoring Scales**

**1. Binary Scoring (0 or 1)**

- 1 = Correct / Pass.
- 0 = Incorrect / Fail.

Example: Is the answer supported by the context?

**2. Three-point Scoring (1–3)**

| Score | Meaning |
| ----- | ------- |
| 1     | Poor    |
| 2     | Average |
| 3     | Good    |

**3. Five-point Scoring (1–5)**

| Score | Meaning   |
| ----- | --------- |
| 1     | Very Poor |
| 2     | Poor      |
| 3     | Average   |
| 4     | Good      |
| 5     | Excellent |

**4. Ten-point Scoring (1–10)**

Provides more granular evaluation when finer distinctions are useful.

### **3. Practical Example**

Suppose the retrieved context says:

"Employees receive 20 annual leaves."

The user asks:

"How many annual leaves do employees receive?"

The generated answer is:

"Employees receive 20 annual leaves per year."

The Judge LLM evaluates it:

**Judge Evaluation Results**

**Accuracy**

## **5/5**

Factually correct.

**Faithfulness**

## **5/5**

Fully supported by the retrieved context.

**Relevance**

## **5/5**

Directly answers the question.

**Completeness**

## **5/5**

Includes the required information.

**Average Score**

# **5.0/5**

### **4. How do we calculate the Overall Score?**

Suppose the Judge LLM assigns:

- Accuracy = 5
- Faithfulness = 4
- Relevance = 5
- Completeness = 4

Average score:

\\[ \frac{5+4+5+4}{4}=4.5 \\]

Overall score = **4.5/5**

You can also use weighted scoring when some evaluation dimensions are more important than others.

For example:

| Metric       | Weight |
| ------------ | ------ |
| Accuracy     | 40%    |
| Faithfulness | 30%    |
| Relevance    | 20%    |
| Completeness | 10%    |

Weighted score:

\\[ (5 \times 0.4)+(4 \times 0.3)+(5 \times 0.2)+(4 \times 0.1) \\]

\= **4.6/5**

### **5. Important: Scoring Thresholds**

In real-world applications, we can define acceptance thresholds.

For example:

| Score   | Decision |
| ------- | -------- |
| 4–5     | Pass     |
| 3–3.9   | Review   |
| Below 3 | Fail     |

These thresholds are application-specific and should be validated.

### **6. Interview-ready answer**

Scoring Criteria define the numerical scale and rules used by a Judge LLM to evaluate generated responses. Common approaches include binary scoring, 1–3 scoring, and 1–5 scoring. We can also use weighted scoring to give more importance to critical dimensions such as accuracy and faithfulness. These scores help compare models, track quality, and establish acceptance thresholds.

**Next topic: Pointwise Evaluation.**