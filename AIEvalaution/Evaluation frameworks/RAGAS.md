# **6. Evaluation Frameworks and Tools**

We'll learn these **one by one**, focusing on:

- What the framework is.
- Why it is used.
- How it works.
- Important features and metrics.
- Practical example.
- When to use it.
- Common interview questions.

## **1. RAGAS (RAG Assessment)**

[Evaluating your RAG Application using RAGAS | In Easy 3 Steps | by Mahimai Raja J | Medium](https://images.openai.com/static-rsc-4/kyNPz8W9MOjMs6dx7r9QAwYCMxhvbDk9uFOZUTfPivi_roOk_ZKQDDHczDpXYBdGAMwKvjMMk-2Nmc_gQbSF4QWZrjWQDeqrdGBvWjJzi2NEREtQN35SXgWmQ_EkYiqcp_PI7OK2u7wFRtYAmf6FkiNAPgezFx7f1R5ev7roH8o?purpose=inline)

Important for interviews

### **1. What is RAGAS?**

**RAGAS is an open-source evaluation framework used to evaluate the quality and performance of Retrieval-Augmented Generation (RAG) applications.**

It helps us understand whether:

- The retriever is fetching relevant documents.
- The LLM is generating accurate answers.
- The generated answer is supported by retrieved context.
- The answer actually addresses the user's question.

### **2. Why do we need RAGAS?**

Imagine you build a chatbot that answers questions using company PDFs.

User asks:

*"What is the company's leave policy?"*

Your RAG application retrieves three documents and generates an answer.

But how do you know:

- Whether the correct documents were retrieved?
- Whether the answer is factually correct?
- Whether the LLM hallucinated information?
- Whether the answer is relevant to the question?

RAGAS helps measure these aspects systematically.

### **3. Important RAGAS metrics**

| Metric             | What it evaluates                             |
| ------------------ | --------------------------------------------- |
| Faithfulness       | Is the answer supported by retrieved context? |
| Answer Relevancy   | Does the answer address the question?         |
| Context Precision  | Are retrieved documents relevant?             |
| Context Recall     | Did retrieval find the necessary information? |
| Answer Correctness | Is the answer factually correct?              |
| Context Relevancy  | How relevant is the retrieved context?        |

These metrics help identify whether problems originate in retrieval or generation.

### **4. How does RAGAS work?**

[𝐑𝐀𝐆 𝐓𝐞𝐬𝐭𝐢𝐧𝐠 𝐈𝐬 𝐏𝐢𝐩𝐞𝐥𝐢𝐧𝐞 𝐓𝐞𝐬𝐭𝐢𝐧𝐠 — 𝐍𝐨𝐭 𝐉𝐮𝐬𝐭 𝐋𝐋𝐌 𝐓𝐞𝐬𝐭𝐢𝐧𝐠 Most RAG systems today are evaluated using one simple check: “Does the answer look correct?” For QA,… | Vignesh Chandramohan](https://images.openai.com/static-rsc-4/KrwHpj2Y7jXcid-S-vq_aokQbfUttOqP_hpt5e8lvOtDk7zpCEzs060qA2hke5kMZBp2-cG3tqnjvI-gJ0YyVx4lO3jxne3osdCNcoslZtOmhFZpSPjRKtSv1cY972Agm4Drg2U0_ebF4a430zKqBeVn7RlDtOUWpsBjnYkUbkk?purpose=inline)

[linkedin.com](https://www.linkedin.com/posts/vigneshchandramohanqamanagergenai_%F0%9D%90%91%F0%9D%90%80%F0%9D%90%86-%F0%9D%90%93%F0%9D%90%9E%F0%9D%90%AC%F0%9D%90%AD%F0%9D%90%A2%F0%9D%90%A7%F0%9D%90%A0-%F0%9D%90%88%F0%9D%90%AC-%F0%9D%90%8F%F0%9D%90%A2%F0%9D%90%A9%F0%9D%90%9E%F0%9D%90%A5%F0%9D%90%A2%F0%9D%90%A7-activity-7406232573577703425-EmBf?utm_source=chatgpt.com)

Typical workflow:

1. Prepare an evaluation dataset containing questions and expected answers.
2. Run questions through your RAG application.
3. Collect retrieved contexts and generated answers.
4. Pass the results to RAGAS.
5. RAGAS calculates evaluation metrics.
6. Analyze scores and improve your RAG pipeline.

### **5. Practical example**

Suppose your RAG application generates:

**Question:** What is the employee's annual leave entitlement?

**Retrieved context:** Employees receive 24 annual leaves.

**Generated answer:** Employees receive 30 annual leaves.

RAGAS can identify:

- Faithfulness: Low — answer contradicts the context.
- Answer Relevancy: Potentially high — it addresses the question.
- Answer Correctness: Low — expected answer is 24.

Notice that an answer can be relevant but still incorrect.

### **6. When should you use RAGAS?**

- Evaluating RAG applications.
- Comparing different embedding models.
- Comparing chunking strategies.
- Testing retrieval quality.
- Measuring hallucinations.
- Evaluating RAG pipeline improvements.

### **7. Interview questions**

1. What is RAGAS?
2. How does RAGAS evaluate a RAG pipeline?
3. What is the difference between Faithfulness and Answer Correctness?
4. What is the difference between Context Precision and Context Recall?
5. Does RAGAS require ground-truth answers for every metric?
6. Can RAGAS evaluate retrieval and generation separately?

### **8. Important interview point: Does RAGAS require ground truth?**

**Not always.**

- Faithfulness: Can evaluate using retrieved context and generated answer.
- Answer Relevancy: Can evaluate using the question and generated answer.
- Context Precision: Some variants require reference answers; others use different approaches.
- Context Recall: Typically uses a reference answer.

RAGAS supports both LLM-based and non-LLM-based metrics. Some metrics need an evaluator LLM, while others use traditional computational methods.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.ragas.io\&sz=32)

Ragas+1



### **9. Remember this for interviews**

**RAGAS = RAG Evaluation + Metrics + Quality Measurement**

One important distinction: RAGAS is primarily an evaluation library, not a vector database or an observability platform.

Official documentation: [RAGAS Documentation](https://docs.ragas.io/en/stable/?trk=public_post_comment-text\&utm_source=chatgpt.com).

**Next topic: DeepEval**

When you're ready, say **next**.