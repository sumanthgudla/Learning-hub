# **Topic 2: Fixed-Size Chunking**

### **1. What is Fixed-Size Chunking?**

Fixed-size chunking is a technique where we split a document into smaller chunks based on a predefined size.

For example, if we configure a chunk size of **500 characters**, the text splitter tries to create chunks containing approximately 500 characters each.

It doesn't necessarily care about sentences, paragraphs, or headings. It primarily focuses on the configured size.

### **2. How does it work?**

Imagine we have a document containing 2,000 characters.

We configure:

- Chunk size = 500
- Chunk overlap = 0

The document gets divided into four chunks.

**Original document (2,000 characters)**

Entire document containing multiple paragraphs and topics...

**After fixed-size chunking**

**Chunk 1**

Characters 1–500

500 chars

**Chunk 2**

Characters 501–1000

500 chars

**Chunk 3**

Characters 1001–1500

500 chars

**Chunk 4**

Characters 1501–2000

500 chars

Each chunk is then independently converted into an embedding and stored in the vector database.

### **3. What happens when we use overlap?**

Suppose we configure:

- Chunk size = 500
- Chunk overlap = 100

Now, the last 100 characters of one chunk are repeated in the next chunk.

**Chunk overlap visualization**

**Chunk 1**

Characters 1–500

Characters 401–500 (last 100)

100 characters repeated

**Chunk 2**

Characters 401–500 (repeated)

Characters 501–900 (new content)

**Why is overlap useful?**

Imagine a sentence gets split between two chunks:

- Chunk 1: "The employee is eligible for maternity"
- Chunk 2: "leave after completing six months of service."

Without overlap, the complete meaning may not be available in either chunk.

Overlap helps preserve surrounding context.

### **4. Python implementation using LangChain**

```
from langchain_text_splitters import CharacterTextSplittertext = """RAG stands for Retrieval Augmented Generation.It retrieves relevant information from documents.The retrieved information is passed to an LLM.The LLM generates an answer based on that context."""splitter = CharacterTextSplitter(    separator=" ",    chunk_size=100,    chunk_overlap=20)chunks = splitter.split_text(text)for i, chunk in enumerate(chunks):    print(f"Chunk {i+1}: {chunk}")
```

Important parameters:

| Parameter         | Purpose                                   |
| ----------------- | ----------------------------------------- |
| `separator`       | Character at which splitting is attempted |
| `chunk_size`      | Maximum target chunk size                 |
| `chunk_overlap`   | Repeated content between chunks           |
| `length_function` | Function used to measure chunk length     |

Note: `CharacterTextSplitter` uses the separator to split text and may produce chunks exceeding the configured size if a segment itself is too large. We'll see a more robust alternative in the next topic.

### **5. Advantages and disadvantages**

**Advantages**

- Simple to implement.
- Fast processing.
- Easy to configure.
- Works well for relatively uniform text.

**Disadvantages**

- Can split sentences in the middle.
- Can break paragraphs and headings.
- May separate important context.
- Doesn't understand the meaning of the text.

### **6. When would you use it?**

For example:

- Large collections of simple TXT files.
- Documents with relatively uniform text.
- Quick prototypes and basic RAG applications.

For complex documents such as pharmaceutical regulatory documents, blindly splitting at fixed character boundaries can break important sections, tables, and regulatory requirements.

### **7. Interview questions**

**Q1. What is fixed-size chunking?**

Breaking documents into chunks based on a predefined size, usually measured in characters or tokens.

**Q2. Why do we use chunk overlap?**

To preserve contextual continuity between consecutive chunks and reduce information loss at chunk boundaries.

**Q3. What is the disadvantage of fixed-size chunking?**

It doesn't understand semantic boundaries and may split sentences, paragraphs, or related information.

**Q4. Does fixed-size chunking understand document meaning?**

No. It primarily uses text length and splitting boundaries, not semantic understanding.

Topic 2 completed

**Next: Recursive Character Text Splitting**

This is particularly important for LangChain RAG applications because it tries to preserve paragraphs and sentences before splitting text into smaller pieces.