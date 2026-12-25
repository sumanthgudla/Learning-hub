5. Exact Match (EM)
1. What is Exact Match?
Exact Match (EM) measures whether the LLM's generated answer matches the expected answer exactly.

In simple terms:

The predicted answer must match the ground-truth answer. Otherwise, it is counted as incorrect.

It is commonly used in question-answering systems, RAG evaluation, and benchmark datasets.
2. How does it work?
Suppose we have an LLM answering questions about company policies.
Question	Expected answer	LLM answer	Result
Office location?	Hyderabad	Hyderabad	1
Notice period?	60 days	30 days	0
Annual leave?	20 days	20 days	1
Working hours?	9 hours	9 hours per day	0

Notice that even though "9 hours per day" conveys the same meaning as "9 hours", strict exact matching may count it as incorrect.
3. Formula
\[
EM = \frac{\text{Exact Correct Matches}}{\text{Total Questions}}
\]

In our example:
\[
EM = \frac{2}{4}\times100 = 50\%
\]

Exact Match result
50%



2 Exact matches2 Mismatches

4. Important: Strict EM vs Normalized EM
In practical LLM evaluation, we often use normalization before comparing answers.

Normalization can include:
- Converting text to lowercase.
- Removing punctuation.
- Removing extra spaces.
- Removing unnecessary articles such as "a", "an", and "the".
- Applying other benchmark-specific preprocessing.
Example:
Expected	Predicted	Strict EM	Normalized EM
Hyderabad	Hyderabad	Match	Match
Hyderabad	hyderabad	Mismatch	Match
The capital is Delhi	Capital is Delhi	Mismatch	Match*

*Assuming the normalization rules remove the article "The".
5. How is EM used in RAG applications?
Suppose you build a RAG chatbot that answers questions using company documents.

You create an evaluation dataset:
- Question: What is the notice period?
- Ground truth: 60 days.
- LLM output: 60 days.
The evaluation system compares the generated answer against the expected answer and assigns:
- 1 = Exact match.
- 0 = No exact match.
This can be automated using evaluation libraries such as Hugging Face Evaluate.
6. Limitations of Exact Match
- Paraphrasing: Correct answers with different wording may fail.
- Additional information: Extra words can cause a mismatch.
- Partial correctness: Partially correct answers are counted as incorrect.
- Generative responses: It is not suitable as the only metric for long, open-ended answers.
7. Interview perspective
Q: What is the difference between Accuracy and Exact Match?

Accuracy measures overall prediction correctness and can be defined using task-specific criteria. Exact Match is a strict comparison metric that checks whether the predicted answer matches the expected answer, usually after optional normalization.

Q: When would you use Exact Match?

I would use it for structured question-answering tasks where there is a well-defined expected answer, such as extracting dates, IDs, names, or answering factual questions with short answers.

Remember:
- EM = Exact answer matching.
- 1 for match, 0 for mismatch.
- Useful for factual QA and structured outputs.
- Not ideal for evaluating semantic correctness.

Completed: 5/15
Next topic: ROUGE Score. Type next to continue.