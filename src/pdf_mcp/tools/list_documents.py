from pathlib import Path

BOOKS_DIR = Path("books_to_read")


def register_document_tools(mcp):

    @mcp.tool(
        description="""
    List all PDF documents available inside the sandboxed document library.

    This tool only exposes PDFs located in the configured books_to_read directory.
    Use this tool before opening or reading a document.

    Returns:
    - document names
    - available PDFs only
    """
    )
    def list_documents():

        pdfs = []

        for path in BOOKS_DIR.glob("*.pdf"):
            pdfs.append(path.name)

        return {"documents": pdfs}
