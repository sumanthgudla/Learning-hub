# **Topic 3: Recursive Character Text Splitting**

### **1. What is Recursive Character Text Splitting?**

Recursive Character Text Splitting is a chunking technique that splits documents using a hierarchy of separators.

Unlike fixed-size chunking, which splits text based primarily on size, recursive splitting **tries to preserve meaningful text boundaries such as paragraphs, sentences, and words.**

It attempts larger boundaries first and moves to smaller boundaries only when necessary.

This is one of the most commonly used chunking techniques in LangChain-based RAG applications.

### **2. How does it work?**

By default, LangChain uses these separators in this order:

```
separators = ["\n\n", "\n", " ", ""]
```

Meaning:

| Priority | Separator | What it splits        |
| -------- | --------- | --------------------- |
| 1        | `\n\n`    | Paragraphs            |
| 2        | `\n`      | Lines                 |
| 3        | `" "`     | Words                 |
| 4        | `""`      | Individual characters |

Let's understand with an example.

Suppose we have a document containing three paragraphs, and we configure a chunk size of 100 characters.

**Step 1:** First, it tries splitting at paragraph boundaries (`\n\n`).

If the resulting pieces fit within the chunk size, it uses them.

**Step 2:** If a paragraph is still too large, it tries splitting at line breaks (`\n`).

**Step 3:** If the lines are still too large, it tries splitting at spaces.

**Step 4:** If even individual words are too large, it falls back to character-level splitting.

**Recursive splitting process**

**Original document**

Large text

**Try paragraph separator**

`\n\n`

Fits

**Keep chunk**

Too large

**Try line separator**

**Try spaces, then characters if needed**

**Final chunks**

Within the target size where possible

### **3. Python implementation using LangChain**

This is the important implementation to remember.

```
from langchain_text_splitters import RecursiveCharacterTextSplittertext = """RAG stands for Retrieval Augmented Generation.It retrieves relevant information from documents.Chunking divides documents into smaller pieces.These chunks are converted into embeddings.The vector database stores the embeddings.The retriever searches for relevant chunks."""splitter = RecursiveCharacterTextSplitter(    chunk_size=100,    chunk_overlap=20,    separators=["\n\n", "\n", " ", ""])chunks = splitter.split_text(text)for i, chunk in enumerate(chunks):    print(f"Chunk {i+1}: {chunk}")
```

**Important parameters:**

| Parameter         | Purpose                                  |
| ----------------- | ---------------------------------------- |
| `chunk_size`      | Maximum target chunk size                |
| `chunk_overlap`   | Overlapping text between chunks          |
| `separators`      | Hierarchy of splitting boundaries        |
| `length_function` | Measures chunk length                    |
| `keep_separator`  | Controls whether separators are retained |

By default, the length function measures characters, not tokens.

### **4. Fixed-size vs Recursive Character Splitting**

| Feature              | Fixed-size      | Recursive               |
| -------------------- | --------------- | ----------------------- |
| Splitting approach   | Size-based      | Hierarchical separators |
| Preserves paragraphs | Not necessarily | Tries to                |
| Preserves sentences  | Not necessarily | Tries to                |
| Complexity           | Simple          | Slightly more complex   |
| Context preservation | Lower           | Better                  |
| Common usage         | Simple text     | General-purpose RAG     |

**Important:** Recursive splitting does not understand the meaning of sentences. It simply follows separator priority. It can still break sentences if necessary.

### **5. When would you use it?**

- General-purpose RAG applications.
- PDF text extraction outputs.
- DOCX and TXT documents.
- Knowledge-base chatbots.
- Documents containing multiple paragraphs.

For example, in a pharmaceutical document RAG system, recursive splitting is a good starting point, but additional document structure awareness may be needed to preserve regulatory sections and tables.

### **6. Interview questions**

**Q1. Why is RecursiveCharacterTextSplitter preferred over CharacterTextSplitter?**

Because it tries multiple separators hierarchically, preserving paragraph and line boundaries where possible, instead of relying on a single separator.

**Q2. Why is it called recursive?**

Because it progressively attempts smaller separators when larger text sections cannot fit within the configured chunk size.

**Q3. Does recursive splitting guarantee sentence boundaries?**

No. It attempts paragraph, line, and word boundaries, but can eventually split at character boundaries.

**Q4. What are the default separators in LangChain?**

`["\n\n", "\n", " ", ""]`

Topic 3 completed

**Next topic: Semantic Chunking**

This is an important concept for AI Engineer interviews because it introduces meaning-based splitting rather than splitting only by character count or separators.