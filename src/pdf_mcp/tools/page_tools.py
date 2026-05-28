import re

from ..manger import pdf_manager

MAX_PAGE_WINDOW = 10

#MARK:---helper functions---
def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()

def extract_page(document_name: str, page_no: int):
    
    pdf = pdf_manager.open_document(document_name)
    total_pages = len(pdf)
    # -----------------------------------------
        # Guard: document bounds
        # -----------------------------------------

    if page_no >= total_pages:
        return {"error": (f"document only contains {total_pages} pages")}

    page = pdf[page_no]

    blocks = page.get_text("blocks")

    reconstructed = {"page_no": page_no, "blocks": []}

    for i, block in enumerate(blocks):
        x0, y0, x1, y1, text, block_no, block_type = block

        text = clean_text(text)

        reconstructed["blocks"].append(
            {"id": i, "type": block_type, "bbox": [x0, y0, x1, y1], "text": text}
        )

    return reconstructed

def register_page_tools(mcp):

    @mcp.tool(
        description="""
        Retrieve metadata and structural information about a PDF document
        from the sandboxed document library.

        This tool provides high-level document information useful for:
        - ingestion planning
        - chunking strategy
        - summarization workflows
        - navigation preparation

        Returns:
        - total page count
        - PDF metadata
        - document dimensions summary

        Only PDFs inside the configured sample_books directory are accessible.
        """
    )
    def get_pdf_info(document_name: str):

        pdf = pdf_manager.open_document(document_name)

        metadata = pdf.metadata or {}

        return {
            "document_name": document_name,
            "page_count": len(pdf),
            "metadata": {
                "title": metadata.get("title", "not available"),
                "author": metadata.get("author", "not available"),
                "subject": metadata.get("subject", "not available"),
                "creator": metadata.get("creator", "not available"),
                "producer": metadata.get("producer", "not available"),
                "creationDate": metadata.get("creationDate", "not available"),
            },
        }

    @mcp.tool(
        description="""
    Retrieve a structured page representation from a PDF document stored in the sandboxed document library.

    This tool reads a single page from the specified PDF and returns normalized text blocks
    extracted using PyMuPDF (fitz).

    Each block contains:
    - id: sequential block identifier within the page
    - type: PyMuPDF block type
    - bbox: bounding box coordinates [x0, y0, x1, y1]
    - text: cleaned textual content

    The returned structure preserves:
    - original reading order
    - semantic separation between blocks
    - spatial layout information

    Use this tool for:
    - page-by-page document reading
    - semantic analysis
    - rule extraction
    - section detection
    - summarization
    - knowledge curation workflows

    Constraints:
    - only PDFs inside the configured books_to_read directory are accessible
    - page numbers are zero-indexed
    - this tool does not perform semantic interpretation or summarization

    Returns:
    {
        "page_no": int,
        "blocks": [
            {
                "id": int,
                "type": int,
                "bbox": [float, float, float, float],
                "text": str
            }
        ]
    }
    """
    )
    def get_page(document_name: str, page_no: int):
        return extract_page(document_name,page_no)

    @mcp.tool(
        description="""
    Retrieve a contiguous range of pages from a PDF document stored in the sandboxed document library.

    This tool is optimized for:
    - multi-page reading
    - section summarization
    - contextual semantic analysis
    - incremental knowledge ingestion
    - long-document workflows

    The returned structure preserves:
    - page boundaries
    - block ordering
    - spatial metadata
    - semantic separation between blocks

    Each page contains:
    - page number
    - normalized text blocks
    - bounding box coordinates
    - PyMuPDF block types

    Constraints:
    - only PDFs inside the configured sample_books directory are accessible
    - page numbers are zero-indexed
    - start_page must be less than or equal to end_page
    - negative page numbers are not allowed
    - requests cannot exceed the configured MAX_PAGE_WINDOW
    - requests cannot exceed the document page count

    This tool does not:
    - summarize content
    - interpret semantics
    - merge blocks
    - extract knowledge automatically

    Use this tool when:
    - reading sections spanning multiple pages
    - summarizing chapters
    - analyzing contextual continuity
    - performing semantic extraction workflows

    Returns:
    {
        "document_name": str,
        "start_page": int,
        "end_page": int,
        "total_pages_returned": int,
        "pages": [
            {
                "page_no": int,
                "blocks": [
                    {
                        "id": int,
                        "type": int,
                        "bbox": [float, float, float, float],
                        "text": str
                    }
                ]
            }
        ]
    }
    """
    )
    def get_pages(document_name: str, start_page: int, end_page: int):

        pdf = pdf_manager.open_document(document_name)

        total_pages = len(pdf)

        # -----------------------------------------
        # Guard: negative pages
        # -----------------------------------------

        if start_page < 0 or end_page < 0:
            return {"error": "page numbers cannot be negative"}

        # -----------------------------------------
        # Guard: invalid range
        # -----------------------------------------

        if start_page > end_page:
            return {"error": "start_page cannot be greater than end_page"}

        # -----------------------------------------
        # Guard: max page window
        # -----------------------------------------

        requested_pages = end_page - start_page + 1

        if requested_pages > MAX_PAGE_WINDOW:
            return {"error": (f"maximum page window is {MAX_PAGE_WINDOW} pages")}

        # -----------------------------------------
        # Guard: document bounds
        # -----------------------------------------

        if end_page >= total_pages:
            return {"error": (f"document only contains {total_pages} pages")}

        # -----------------------------------------
        # Extract pages
        # -----------------------------------------

        pages = []

        for page_no in range(start_page, end_page + 1):
            page = extract_page(document_name=document_name, page_no=page_no)

            pages.append(page)

        return {
            "document_name": document_name,
            "start_page": start_page,
            "end_page": end_page,
            "total_pages_returned": len(pages),
            "pages": pages,
        }
                
            
