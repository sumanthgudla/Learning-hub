2. Precision
1. What is Precision?
Precision measures how many of the positive predictions made by a model are actually correct.

In simple terms:

Out of everything the model predicted as positive, how many were genuinely positive?

In LLM evaluation, precision is useful when evaluating classification tasks, information extraction, and identifying relevant results.
2. Formula
\[
Precision = \frac{TP}{TP+FP}
\]

Where:
- TP (True Positive): Model predicted positive, and it was actually positive.
- FP (False Positive): Model predicted positive, but it was actually negative.
3. Example
Imagine an LLM-based spam detection system that analyzes 100 emails.
- 20 emails are predicted as spam.
- Out of those 20, only 15 are actually spam.
- The remaining 5 are legitimate emails incorrectly classified as spam.
\[
Precision = \frac{15}{15+5}=0.75
\]

Visual representation
15
True Positives
Correctly identified spam
5
False Positives
Legitimate emails marked as spam

75%
Precision

15 correct spam predictions out of 20 spam predictions.

4. How is Precision used in LLM applications?
Consider a RAG chatbot retrieving documents from a knowledge base.

User asks: "What is the company's leave policy?"

The system retrieves 5 documents:
Retrieved document	Relevant?
Leave policy	Yes
Annual leave rules	Yes
Salary structure	No
Holiday calendar	Yes
Office infrastructure	No

\[
Precision = \frac{3}{5}=60\%
\]

This means 60% of the retrieved documents are relevant to the question.

Important: This is retrieval precision, not necessarily answer precision.
5. When is Precision important?
Precision is especially important when false positives are costly.

Examples:
- Spam detection: Avoid marking legitimate emails as spam.
- Medical AI: Avoid incorrectly flagging patients as having a condition.
- RAG: Avoid retrieving irrelevant documents.
- Fraud detection: Avoid unnecessarily flagging legitimate transactions.
6. Precision vs Accuracy
Accuracy	Precision
Overall correctness	Correctness of positive predictions
Considers all predictions	Focuses on positive predictions
TP + TN matter	TP and FP matter
Overall performance	False-positive control

7. Interview perspective
Q: What is Precision in LLM evaluation?

Precision measures the proportion of predicted positive results that are actually relevant or correct. For example, in RAG retrieval, if the system retrieves 10 documents and 8 are relevant, precision is 80%. It helps evaluate how effectively the system avoids irrelevant results.

Remember:
- Precision = How many predicted positives are correct?
- High precision = Fewer false positives.
- Important for RAG retrieval and classification.

Completed: 2/15
Next topic: Recall. Type next to continue.