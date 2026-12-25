## **7. BLEU Score**

### **1. What is BLEU?**

BLEU stands for **Bilingual Evaluation Understudy**.

It is a metric used to evaluate generated text by comparing it against one or more reference texts.

It measures how many words or word sequences in the generated text match the reference text.

In simple terms:

**BLEU checks how much of the generated text is supported by the reference text through word overlap.**

It is traditionally used for:

- Machine translation.
- Text generation.
- Language generation evaluation.

### **2. How does BLEU work?**

Suppose you are building an English-to-French translation application.

**Reference translation:**

"The cat is sitting on the mat."

**LLM-generated translation (translated back for illustration):**

"The cat sits on the mat."

BLEU compares the individual words and consecutive word sequences between the generated text and reference.

**Text comparison**

REFERENCE

The cat is sitting on the mat.

GENERATED

The cat sits on the mat.

Matching words

The

cat

on

the

mat

The matching word sequences contribute to the BLEU score.

### **3. How is BLEU calculated?**

BLEU primarily uses two concepts:

**A. Modified N-gram Precision**

It measures how many generated words or word sequences match the reference.

- Unigram: Individual words.
- Bigram: Two consecutive words.
- Trigram: Three consecutive words.
- 4-gram: Four consecutive words.

For example:

Reference: "AI improves healthcare systems."

Generated: "AI improves healthcare technology."

Matching bigrams:

- AI improves
- improves healthcare

**B. Brevity Penalty (BP)**

BLEU penalizes generated sentences that are too short compared with the reference.

This prevents a model from achieving a high score simply by generating a few common matching words.

### **4. BLEU Formula**

\\[ BLEU = BP \times \exp\left(\sum\_{n=1}^{N}w_n\log p_n\right) \\]

Where:

- \\(BP\\) = Brevity Penalty.
- \\(p_n\\) = Modified precision for n-grams.
- \\(w_n\\) = Weight assigned to each n-gram.
- \\(N\\) = Maximum n-gram size (commonly 4).

You don't need to memorize the mathematical derivation initially. Understand modified precision and brevity penalty.

### **5. How is BLEU used in LLM applications?**

Imagine building an AI translation application.

Input:

"Good morning, how are you?"

Expected French translation:

"Bonjour, comment allez-vous?"

LLM generates:

"Bonjour, comment ça va?"

You compare the generated translation against the reference using BLEU.

A higher BLEU score generally indicates greater n-gram overlap with the reference translation.

### **6. ROUGE vs BLEU**

This is a frequently asked interview question.

| ROUGE                          | BLEU                             |
| ------------------------------ | -------------------------------- |
| Traditionally recall-oriented  | Traditionally precision-oriented |
| Measures reference coverage    | Measures generated-text overlap  |
| Commonly used in summarization | Commonly used in translation     |
| ROUGE-1, ROUGE-2, ROUGE-L      | BLEU-1 through BLEU-4            |

**Easy way to remember:**

- ROUGE → How much reference content did we capture?
- BLEU → How much generated content matches the reference?

### **7. Limitations of BLEU**

- Does not understand semantic meaning.
- Correct paraphrased answers may receive low scores.
- Different valid translations may be penalized.
- High BLEU does not guarantee factual correctness.

### **8. Interview perspective**

**Q: What is BLEU Score in LLM evaluation?**

BLEU is a reference-based evaluation metric that measures modified n-gram precision between generated text and reference text. It also uses a brevity penalty to penalize overly short outputs. It is traditionally used for machine translation.

**Q: Difference between BLEU and ROUGE?**

BLEU focuses on precision of generated n-grams, whereas ROUGE traditionally focuses on recall of reference n-grams. BLEU is commonly used in translation and ROUGE in summarization.

**Remember:**

- BLEU = Bilingual Evaluation Understudy.
- Measures n-gram precision.
- Uses brevity penalty.
- Traditionally used for machine translation.

Completed: 7/15

**Next topic: METEOR Score**. Type **next** to continue.