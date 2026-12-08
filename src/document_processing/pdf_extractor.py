from typing import Any, TypedDict

import pymupdf


class ExtractedPage(TypedDict):
    page_number: int
    text: str


class PdfExtraction(TypedDict):
    metadata: dict[str, Any]
    page_count: int
    pages: list[ExtractedPage]
    pages_without_text: list[int]


def extract_pdf(pdf_path: str) -> PdfExtraction:
    """
    Extract metadata and page-level text from a PDF.

    Args:
        pdf_path: Path to the PDF file.

    Returns:
        Metadata, total page count, extracted page text, and pages without text.

    Raises:
        Any exception raised while opening or extracting from the PDF.
    """
    with pymupdf.open(pdf_path) as pdf_document:
        metadata = dict(pdf_document.metadata)
        page_count = len(pdf_document)
        pages: list[ExtractedPage] = []
        pages_without_text: list[int] = []

        for page_index in range(page_count):
            page_number = page_index + 1
            text = pdf_document[page_index].get_text()
            pages.append({"page_number": page_number, "text": text})
            if not text.strip():
                pages_without_text.append(page_number)

        result: PdfExtraction = {
            "metadata": metadata,
            "page_count": page_count,
            "pages": pages,
            "pages_without_text": pages_without_text,
        }

    return result
