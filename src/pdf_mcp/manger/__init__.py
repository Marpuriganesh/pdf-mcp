from .pdf_manager import PDFManager


pdf_manager = PDFManager("books_to_read")

__all__ = [
    'PDFManager',
    'pdf_manager'
]