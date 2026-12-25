# **Topic 6: Document-Based Chunking**

### **1. What is Document-Based Chunking?**

Document-based chunking is a technique where text is divided based on the **structure and organization of the original document**, rather than simply using character counts or sentence counts.

It considers elements such as:

- Document boundaries
- Pages
- Headings and subheadings
- Sections
- Paragraphs
- Tables
- Chapters

The goal is to preserve the logical structure of the original document.

### **2. Why do we need it?**

Imagine you are building a RAG application for pharmaceutical regulatory documents.

A document might look like this:

## **Clinical Trial Report**

**1. Introduction**

Background and purpose of the clinical study.

**2. Study Design**

- Study objectives
- Patient selection
- Research methodology

**3. Clinical Results**

- Patient demographics
- Safety results
- Efficacy results

**4. Conclusion**

Summary of clinical findings.

Suppose a user asks:

*"What were the safety results of the clinical trial?"*

If we blindly split every 500 characters, we might separate the heading from its content or mix safety results with unrelated information.

Document-based chunking tries to preserve these logical sections.

### **3. How does it work?**

Consider this document structure:

**Clinical Trial Report**

**Section 1: Introduction**

Introduction content...

**Section 2: Study Design**

Study design content...

**Section 3: Clinical Results**

Clinical results content...

**Resulting chunks**

Chunk 1 → Introduction

Chunk 2 → Study Design

Chunk 3 → Clinical Results

Typical process:

1. Extract document structure.
2. Identify headings and sections.
3. Group content under the relevant headings.
4. Split oversized sections into smaller chunks.
5. Attach document metadata.
6. Generate embeddings and store the chunks.

### **4. Python implementation using LangChain**

One useful approach is `MarkdownHeaderTextSplitter`.

Suppose your document is in Markdown format:

```
from langchain_text_splitters import (    MarkdownHeaderTextSplitter,    RecursiveCharacterTextSplitter)text = """# Clinical Trial Report## IntroductionBackground of the clinical study.## Study DesignPatient selection and methodology.## Clinical ResultsSafety and efficacy findings."""headers_to_split_on = [    ("#", "Header 1"),    ("##", "Header 2")]markdown_splitter = MarkdownHeaderTextSplitter(    headers_to_split_on=headers_to_split_on)documents = markdown_splitter.split_text(text)for doc in documents:    print(doc.page_content)    print(doc.metadata)
```

Here, the splitter identifies Markdown headings and associates the relevant heading information with each document's metadata.

**Important:** Header splitting alone doesn't guarantee that every section fits your desired chunk size.

We can combine it with recursive splitting:

```
text_splitter = RecursiveCharacterTextSplitter(    chunk_size=500,    chunk_overlap=50)final_chunks = text_splitter.split_documents(documents)
```

This gives us two levels of processing:

- First: Split based on document structure.
- Second: Split oversized sections based on size.

### **5. What about PDF and DOCX documents?**

Different formats require different approaches.

| Format   | Possible splitting strategy |
| -------- | --------------------------- |
| PDF      | Page and heading-based      |
| DOCX     | Heading and paragraph-based |
| Markdown | Header-based                |
| HTML     | DOM elements and headings   |
| CSV      | Row or record-based         |

For PDFs, we may use tools such as PyMuPDF or Unstructured to extract page content, headings, and tables before chunking.

### **6. How is metadata useful here?**

Suppose we generate these chunks:

```
{    "content": "Safety results of the clinical trial...",    "metadata": {        "document": "Clinical_Report.pdf",        "page": 12,        "section": "Clinical Results",        "subsection": "Safety Results"    }}
```

When a user asks about safety results, metadata can help us filter and retrieve the relevant section.

This also helps with citations and source tracking.

### **7. Advantages and disadvantages**

**Advantages**

- Preserves document organization.
- Keeps headings associated with content.
- Better suited for structured documents.
- Supports page-level citations and traceability.
- Useful for enterprise document RAG.

**Disadvantages**

- Requires document structure extraction.
- PDFs may have inconsistent formatting.
- Scanned documents need OCR.
- Some documents don't have clear headings.
- Large sections still need additional chunking.

### **8. Interview questions**

**Q1. What is document-based chunking?**

It divides documents according to their logical structure, such as pages, headings, sections, and paragraphs, rather than relying only on fixed text length.

**Q2. Why is it useful for enterprise RAG?**

Because enterprise documents often contain structured information, and preserving that structure improves retrieval relevance and source traceability.

**Q3. Can we combine document-based and recursive chunking?**

Yes. First split based on document headings and sections, then use recursive splitting to control the size of oversized sections.

**Q4. What is MarkdownHeaderTextSplitter?**

A LangChain text splitter that divides Markdown content based on heading levels and stores heading information as metadata.

Topic 6 completed

**Next: Parent-Child Chunking**

This is an important production RAG concept. We'll understand how smaller chunks are used for retrieval while larger parent chunks provide context to the LLM.