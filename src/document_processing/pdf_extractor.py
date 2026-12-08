import pymupdf

def extract_text_from_pdf(
    pdf_path: str = "/Users/apple/Intelligent-Document-Processing/data/input/Invoice_INV-2026-001.pdf",
) -> dict:
    """
    Extracts text from a PDF file using PyMuPDF.

    Args:
        pdf_path (str): The path to the PDF file.
    """
    text_data = {}
    try:
        # Open the PDF file
        pdf_document = pymupdf.open(pdf_path)
        
        # Iterate through each page and extract text
        for page_number in range(len(pdf_document)):
            page = pdf_document[page_number]
            text_data[page_number + 1] = page.get_text()
        
        pdf_document.close()
    except Exception as e:
        print(f"An error occurred while extracting text from the PDF: {e}")
    
    return text_data

print(extract_text_from_pdf())