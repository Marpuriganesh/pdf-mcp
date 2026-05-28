# PDF-MCP

A lightweight MCP server for structured PDF reading using PyMuPDF (`fitz`).

This project is designed for:

* local LLM workflows
* long-document ingestion
* semantic extraction pipelines
* knowledge base generation
* agentic document navigation

The MCP exposes controlled tools that allow LLMs to:

* discover PDFs
* inspect document metadata
* read pages incrementally
* process multi-page windows
* preserve spatial document structure

This project intentionally avoids:

* direct filesystem access
* unrestricted document loading
* raw SQL generation
* massive context dumps

Instead, it provides:

```text
controlled semantic document access
```

---

# Goals

The primary goal of this project is to support:

* local AI systems
* long-running ingestion workflows
* structured knowledge extraction

Example use cases:

* building domain-specific knowledge bases
* extracting semantic rules from books
* architectural/Vastu analysis
* summarization pipelines
* retrieval systems
* document reasoning agents

---

# Architecture

```text
LLM / LangGraph
        ↓
    PDF-MCP
        ↓
   PyMuPDF (fitz)
        ↓
 Structured Page Data
```

The MCP acts as:

```text
document navigation infrastructure
```

NOT:

```text
a chatbot memory system
```

---

# Features

## Current Features

* PDF discovery
* PDF metadata inspection
* Single-page extraction
* Multi-page extraction
* Structured block-based output
* Page boundary preservation
* Bounding box metadata
* Cached PDF loading
* Sandboxed document access

---

# Why Block-Based Extraction?

Instead of flattening pages into giant text blobs, the MCP preserves:

* block boundaries
* reading order
* layout structure
* positional metadata

This improves:

* semantic extraction
* section detection
* summarization quality
* downstream reasoning

Example block:

```json
{
  "id": 0,
  "type": 0,
  "bbox": [19.9, 5.8, 212.0, 21.2],
  "text": "Further on, Saint Parashar narrated..."
}
```

---

# Folder Structure

```text
pdf_mcp/
│
├── __mcp__server.py
│
├── tools/
│   ├── document_tools.py
│   └── page_tools.py
│
├── managers/
│   ├── __init__.py
│   └── pdf_manager.py
│
├── parsers/
│   └── pymupdf_parser.py
│
├── sample_books/
│
├── pyproject.toml
└── README.md
```

---

# Installation

## Using uv

```bash
uv venv
source .venv/bin/activate

uv pip install pymupdf mcp
```

---

# Running The MCP Server

## SSE Transport

```python
mcp.run(
    transport="sse",
    host="127.0.0.1",
    port=8000
)
```

Run:

```bash
python __mcp__server.py
```

---

# Example Tool Registration

```python
from mcp.server.fastmcp import FastMCP

from tools.document_tools import register_document_tools
from tools.page_tools import register_page_tools

mcp = FastMCP("pdf-mcp")

register_document_tools(mcp)
register_page_tools(mcp)

if __name__ == "__main__":
    mcp.run(
        transport="sse",
        host="127.0.0.1",
        port=8000
    )
```

---

# Available Tools

---

## `list_documents`

List all PDFs available inside the sandboxed document library.

### Returns

```json
{
  "documents": [
    "vastu.pdf",
    "architecture.pdf"
  ]
}
```

---

## `get_pdf_info`

Retrieve metadata and structural information about a PDF document.

### Returns

```json
{
  "document_name": "vastu.pdf",
  "page_count": 1204,
  "has_toc": true,
  "metadata": {
    "title": "Ancient Science of Vastu"
  }
}
```

---

## `get_page`

Retrieve a structured representation of a single PDF page.

### Returns

```json
{
  "page_no": 83,
  "blocks": [
    {
      "id": 0,
      "type": 0,
      "bbox": [19.9, 5.8, 212.0, 21.2],
      "text": "..."
    }
  ]
}
```

---

## `get_pages`

Retrieve a contiguous page window from a PDF.

Designed for:

* summarization
* semantic extraction
* contextual reading
* long-document ingestion

### Constraints

* maximum page window enforced
* zero-indexed pages
* sandboxed document access only

### Returns

```json
{
  "document_name": "vastu.pdf",
  "start_page": 10,
  "end_page": 15,
  "pages": [...]
}
```

---

# PDF Caching

The system uses a lightweight in-memory PDF cache.

Benefits:

* avoids reopening PDFs repeatedly
* improves sequential page access
* reduces filesystem overhead

Managed by:

```python
PDFManager
```

---

# Design Philosophy

This project intentionally separates:

| Layer     | Responsibility             |
| --------- | -------------------------- |
| MCP Tools | LLM-facing APIs            |
| Managers  | document lifecycle         |
| Parsers   | extraction logic           |
| LLM       | reasoning/orchestration    |
| SQLite    | persistent semantic memory |

---

# Important Principles

## No SQL Generation By LLMs

The LLM should never generate raw SQL queries.

Instead:

* MCP tools expose semantic operations
* SQLite remains internal implementation detail

---

## Stateless LLM Calls

The system is designed for:

```text
external persistent state
```

NOT:

```text
massive conversational memory
```

This is critical for:

* local models
* long-running ingestion
* scalable orchestration

---

# Recommended Future Integration

```text
LangGraph
    ↓
PDF-MCP
    ↓
Knowledge-MCP
    ↓
SQLite
```

This enables:

* resumable ingestion
* semantic memory
* structured knowledge extraction
* scalable workflows

---

# Planned Features

* text search
* TOC navigation
* page image extraction
* OCR support
* semantic section detection
* embedding generation
* rule extraction helpers
* ingestion checkpoints
* document chunking strategies

---

# Example Use Case

```text
1. Discover PDFs
2. Inspect document metadata
3. Read pages incrementally
4. Summarize sections
5. Extract semantic rules
6. Store knowledge in SQLite
7. Query rules later for reasoning
```

Example domain:

```text
Vastu Shastra knowledge extraction
```

---

# Technologies

* Python
* MCP
* PyMuPDF (`fitz`)
* SQLite
* LangGraph (planned)
* Local LLMs via LM Studio

---

# License

MIT License.
