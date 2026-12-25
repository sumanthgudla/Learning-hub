## **2. DeepEval**

[Third-party Scorers | MLflow](https://images.openai.com/static-rsc-4/mrVMeCK19dVjDf6qYDwFuVz2aqBtcFKeZL-GaNkzPhOWIDyL2oeGZnxqqeHjmbGFKad3ZEV8QWbz94F7imaniBIsMW0XaKOdpLHkk3LyiGDI5mFZKHC_sNAzFSej3SZohCS0PRRHbaivgx6fGKPYiWQEVV-ckWAdWEfLozlz_-k?purpose=inline)

Important for interviews

### **1. What is DeepEval?**

**DeepEval is an open-source LLM evaluation framework used to test, measure, and validate the quality of LLM applications.**

Think of it as **Pytest for LLM applications**.

Just as Pytest tests your Python functions, DeepEval tests your AI application's responses using evaluation metrics.

It supports:

- RAG applications.
- AI agents.
- Chatbots.
- Multi-turn conversations.
- MCP applications.
- Safety and hallucination testing.

[image](https://www.google.com/s2/favicons?domain=https://deepeval.com\&sz=32)

DeepEval - The LLM Evaluation Framework+1

### **2. Why do we need DeepEval?**

Imagine you developed a customer support AI chatbot.

You need to verify:

- Is the answer correct?
- Is it hallucinating?
- Is it relevant?
- Is it following instructions?
- Is it completing the user's task?
- Is it generating harmful responses?

Instead of manually checking every response, DeepEval automates these evaluations.

### **3. Important DeepEval metrics**

| Metric               | Purpose                             |
| -------------------- | ----------------------------------- |
| Answer Relevancy     | Checks answer relevance             |
| Faithfulness         | Checks contextual grounding         |
| Hallucination        | Detects unsupported information     |
| Contextual Precision | Evaluates retrieved context ranking |
| Contextual Recall    | Evaluates retrieval completeness    |
| Toxicity             | Detects harmful language            |
| Bias                 | Detects biased responses            |
| GEval                | Custom LLM-based evaluation         |
| Task Completion      | Evaluates agent task completion     |
| JSON Correctness     | Checks structured JSON output       |

[image](https://www.google.com/s2/favicons?domain=https://deepeval.com\&sz=32)

DeepEval - The LLM Evaluation Framework+1

### **4. How does DeepEval work?**

[Decode LLM Quality - Eval Testing and Benchmarking LLMs: An Evaluation Guide](https://images.openai.com/static-rsc-4/lCEi6SGNYOQDcPI8dkVTAXMjbMHNliSIhOQzW3jnxqJaRqdU175UvVvmsXzW3Vz3VuP7TX3lJg_6YwQAkw2mkf6W7qgiCX8o6_b5bVErlwdpTGKwKpzNA8bjEwy9BZqYfDkIyHZsNvzU8Hb_J5Za3tcnmG6wcWMV7KnIoHkYOq4?purpose=inline)

[blog.incubyte.co](https://blog.incubyte.co/blog/eval-testing/?utm_source=chatgpt.com)

Typical workflow:

1. Create evaluation test cases.
2. Execute your AI application.
3. Capture actual outputs.
4. Select evaluation metrics.
5. Run DeepEval.
6. Get scores and explanations.
7. Pass or fail tests based on thresholds.

### **5. Important concepts in DeepEval**

**A. LLMTestCase**

Represents one test interaction.

Example:

```
from deepeval.test_case import LLMTestCasetest_case = LLMTestCase(    input="What is RAG?",    actual_output="RAG combines retrieval and generation.",    expected_output="RAG retrieves external information "                    "and uses an LLM to generate answers.")
```

**B. Metrics**

Define what you want to evaluate.

```
from deepeval.metrics import AnswerRelevancyMetricmetric = AnswerRelevancyMetric(threshold=0.7)
```

**C. Evaluation**

Execute the evaluation.

```
from deepeval import evaluateevaluate(    test_cases=[test_case],    metrics=[metric])
```

**D. Threshold**

Defines the minimum acceptable evaluation score.

For example:

- Score: 0.90
- Threshold: 0.70
- Result: PASS

If score is below 0.70, the test fails.

[image](https://www.google.com/s2/favicons?domain=https://deepeval.com\&sz=32)

DeepEval - The LLM Evaluation Framework+1

### **6. What is G-Eval in DeepEval?**

G-Eval is a technique for evaluating LLM outputs using an LLM-as-a-Judge approach.

You define evaluation criteria in natural language.

For example:

*"Evaluate whether the answer is professional, accurate, and easy to understand."*

The judge evaluates the response against those criteria and generates a score.

Useful for subjective evaluations such as:

- Professionalism.
- Helpfulness.
- Tone.
- Clarity.
- Custom business requirements.

[image](https://www.google.com/s2/favicons?domain=https://deepeval.com\&sz=32)

DeepEval - The LLM Evaluation Framework

### **7. End-to-end vs Component-level Evaluation**

DeepEval supports different evaluation levels.

| Type             | What it evaluates                                |
| ---------------- | ------------------------------------------------ |
| End-to-end       | Complete application input and output            |
| Component-level  | Individual components like retriever or LLM      |
| Trajectory-based | Complete sequence of agent decisions and actions |

Example:

For an AI agent:

- End-to-end: Did the agent complete the task?
- Component-level: Did the search tool return correct results?
- Trajectory-based: Did the agent follow the correct sequence of actions?

[image](https://www.google.com/s2/favicons?domain=https://deepeval.com\&sz=32)

DeepEval - The LLM Evaluation Framework+1

### **8. When should you use DeepEval?**

- Automating LLM testing.
- Testing RAG pipelines.
- Evaluating AI agents.
- Running evaluations in CI/CD pipelines.
- Detecting hallucinations and toxicity.
- Creating custom evaluation metrics.
- Preventing regressions after prompt or model changes.

### **9. DeepEval vs RAGAS**

| Feature            | RAGAS                  | DeepEval               |
| ------------------ | ---------------------- | ---------------------- |
| Primary focus      | RAG evaluation         | General LLM evaluation |
| RAG metrics        | Yes                    | Yes                    |
| Agent evaluation   | Limited focus          | Yes                    |
| Custom metrics     | Yes                    | Yes                    |
| Safety evaluation  | Available capabilities | Yes                    |
| Pytest integration | Not its main focus     | Yes                    |

**Interview tip:** RAGAS is particularly focused on RAG evaluation, whereas DeepEval provides a broader testing framework for LLM applications, including RAG, agents, and chatbots.

### **10. Important interview questions**

1. What is DeepEval?
2. Why is DeepEval called Pytest for LLMs?
3. What is an LLMTestCase?
4. What is the difference between a test case and a metric?
5. What is G-Eval?
6. What is the purpose of a threshold?
7. How do you integrate DeepEval into CI/CD?
8. What is the difference between end-to-end and component-level evaluation?
9. How do you evaluate an AI agent using DeepEval?
10. What is the difference between RAGAS and DeepEval?

**Remember:**

DeepEval = LLM Testing + Evaluation Metrics + Automated Testing + CI/CD Integration.

Official documentation: [DeepEval Documentation](https://deepeval.com/docs/introduction?utm_source=chatgpt.com).

**Next topic: 3. TruLens**

Say **next** when ready.