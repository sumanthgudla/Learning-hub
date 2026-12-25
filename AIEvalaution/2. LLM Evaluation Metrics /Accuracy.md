Let's start with the first topic: Accuracy.
1. Accuracy
1. What is Accuracy?
Accuracy measures how many predictions made by a model are correct out of all predictions.

In LLM evaluation, it measures how frequently an LLM produces the correct answer compared to the expected answer (ground truth).
2. Formula
\[
Accuracy = \frac{Correct\ Predictions}{Total\ Predictions}
\]

To express it as a percentage:
\[
Accuracy(\%) = \frac{Correct}{Total}\times100
\]

3. Example
Suppose you are evaluating an LLM using 100 questions.
- Total questions: 100
- Correct answers: 85
- Incorrect answers: 15
\[
Accuracy = \frac{85}{100}\times100 = 85\%
\]

Visual representation
85%
Overall accuracy





85 Correct

15 Incorrect


4. How is Accuracy used in LLM evaluation?
Consider a RAG-based chatbot answering questions about company policies.
Question	Expected answer	LLM result	
Leave policy?	20 days	20 days	Correct
Office location?	Hyderabad	Bangalore	Wrong
Working hours?	9 hours	9 hours	Correct
Notice period?	60 days	60 days	Correct

Accuracy = 3/4 = 75%.
5. Important limitations
Accuracy alone is not always sufficient for evaluating LLMs.
- Different valid answers: An LLM may provide a correct answer using different wording.
- Partial correctness: An answer may be partially correct but counted as incorrect.
- Hallucination: A fluent answer may look correct but contain fabricated information.
- Class imbalance: Accuracy can be misleading when one class dominates the dataset.
For example, if 95 out of 100 questions have the answer "Yes", a model that always predicts "Yes" achieves 95% accuracy but fails on every "No" question.
6. Interview perspective
Q: How do you evaluate accuracy in an LLM application?

I create an evaluation dataset containing questions and expected answers. I run the LLM against these questions, compare its outputs with the ground truth, and calculate the percentage of correct predictions. For free-form responses, I may use semantic similarity or an LLM-as-a-judge instead of exact string matching.

Remember:
- Accuracy = Overall correctness.
- Higher accuracy = More correct predictions.
- Not sufficient alone for evaluating generative responses.

Completed: 1/15
Next topic: Precision

When you're ready, type next.