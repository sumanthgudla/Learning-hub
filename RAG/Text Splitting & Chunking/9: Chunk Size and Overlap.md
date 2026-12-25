# **Topic 9: Chunk Size and Overlap**

This is one of the most important topics in RAG interviews because choosing the wrong chunk size can significantly affect retrieval quality and LLM responses.

## **1. What is Chunk Size?**

Chunk size defines how much text is included in a single chunk when splitting a document.

For example, suppose we configure:

```
chunk_size = 500
```

Each chunk will contain approximately 500 units of text.

**Important:** Those units depend on the splitter's length function. They could be characters or tokens.

Consider a 5,000-character document:

- Chunk size = 500 characters.
- Total chunks = approximately 10.
- Each chunk contains approximately 500 characters.

## **2. What is Chunk Overlap?**

Chunk overlap defines how much content is repeated between consecutive chunks.

For example:

```
chunk_size = 500chunk_overlap = 100
```

The last 100 characters of one chunk are repeated at the beginning of the next chunk.

**Chunk overlap visualization**

**Chunk 1**

Characters 1–500

1–400

401–500

**Chunk 2**

Characters 401–900

401–500

501–900

Repeated 100 characters

Overlap helps preserve context when information crosses chunk boundaries.

## **3. What happens with different chunk sizes?**

Let's understand the trade-offs.

**Small chunks**

Example: 100 tokens

1

2

3

4

5

6

7

8

- More precise retrieval in some cases.
- Less surrounding context.
- More chunks and embeddings.

  **Medium chunks**

  Example: 500 tokens

  Chunk 1

  Chunk 2

  Chunk 3

  Chunk 4
- Balance between context and precision.
- Often a good starting point.

  **Large chunks**

  Example: 2,000 tokens

  Large chunk 1

  Large chunk 2
- More surrounding context.
- Can include unrelated information.
- May reduce retrieval precision.

These are general trade-offs, not guaranteed outcomes.

## **4. What happens with different overlap values?**

| Overlap | Effect                                     |
| ------- | ------------------------------------------ |
| 0       | No repeated content                        |
| 10%     | Small context continuity                   |
| 20%     | Moderate context continuity                |
| 50%     | High duplication and storage               |
| 80%     | Excessive duplication in many applications |

For example, with a chunk size of 500 tokens:

- 0 overlap = 500 new tokens per chunk.
- 50 overlap = 450 new tokens per chunk.
- 100 overlap = 400 new tokens per chunk.

Higher overlap increases the number of chunks and indexing/storage costs for the same document.

## **5. How do we calculate the number of chunks?**

For a simple fixed-window splitter, assuming the document length is at least the chunk size:

\\[ N = \left\lceil\frac{L-O}{C-O}\right\rceil \\]

Where:

- \\(N\\) = Number of chunks
- \\(L\\) = Document length
- \\(C\\) = Chunk size
- \\(O\\) = Overlap

Example:

- Document length = 5,000 tokens
- Chunk size = 500 tokens
- Overlap = 100 tokens

\\[ N = \left\lceil\frac{5000-100}{500-100}\right\rceil \\]

\\[ N = \lceil 12.25 \rceil = 13 \\]

This is an idealized calculation for fixed-window chunking. Actual splitters may produce different counts due to separators and boundary handling.

## **6. How do you choose the right chunk size in production?**

There is no universally correct chunk size.

A practical starting point:

| Document type              | Starting range   |
| -------------------------- | ---------------- |
| FAQ                        | 100–300 tokens   |
| General knowledge articles | 300–500 tokens   |
| Technical documentation    | 400–800 tokens   |
| Research papers            | 500–1,000 tokens |
| Long regulatory sections   | 500–1,000 tokens |

These are experimental starting ranges, not fixed industry standards.

For a pharmaceutical regulatory RAG application, I would initially test:

- Chunk size: 500 tokens.
- Overlap: 50–100 tokens.
- Recursive or document-aware splitting.
- Preserve section headings and page metadata.

Then evaluate retrieval quality using a representative question-and-answer dataset.

## **7. How do you optimize chunk size?**

In production, I would follow this process:

1. Start with a reasonable chunk size.
2. Create a representative evaluation dataset.
3. Run retrieval for different chunk sizes.
4. Measure retrieval precision and recall.
5. Evaluate answer quality and context relevance.
6. Compare latency, token consumption, and embedding costs.
7. Select the configuration that provides the best overall trade-off.

Some important metrics:

- **Precision\@K:** How many retrieved chunks are relevant?
- **Recall\@K:** How many of the relevant chunks were retrieved?
- **MRR:** How highly is the first relevant result ranked?
- **Faithfulness:** Is the generated answer supported by retrieved context?

## **8. Python implementation**

```
from langchain_text_splitters import RecursiveCharacterTextSplittersplitter = RecursiveCharacterTextSplitter(    chunk_size=500,    chunk_overlap=100,    length_function=len)chunks = splitter.split_text(text)print("Total chunks:", len(chunks))for chunk in chunks:    print(len(chunk), chunk)
```

Remember: `length_function=len` means the size is measured in characters, not tokens.

## **9. Interview questions**

**Q1. What is chunk size?**

The maximum target length of text included in a chunk.

**Q2. What is chunk overlap?**

The repeated content between consecutive chunks to preserve contextual continuity.

**Q3. What happens if chunk size is too small?**

Important context may be lost, and the system may retrieve incomplete information.

**Q4. What happens if chunk size is too large?**

Chunks may contain unrelated information, reducing retrieval precision and increasing context consumption.

**Q5. How do you select chunk size in production?**

I experiment with different chunk sizes and overlap values, evaluate retrieval precision, recall, answer quality, latency, and cost, and select the best-performing configuration.

**Q6. Does increasing overlap always improve RAG?**

No. Excessive overlap creates duplicate content, increases storage and embedding costs, and can introduce redundant retrieval results.

Topic 9 completed

**Next: Token-Based Chunking**

We'll understand tokens versus characters, why token-based chunking matters for LLM context windows, and how to implement it using LangChain.