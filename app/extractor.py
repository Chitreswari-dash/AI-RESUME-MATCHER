import pdfplumber


def extract_text_from_pdf(pdf_path):
    """
    Extract all text from a PDF file page by page using pdfplumber.
    Raises ValueError if no text can be extracted (e.g. scanned image PDFs).
    """
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        raise ValueError(f"Could not read PDF: {str(e)}")

    if not text.strip():
        raise ValueError(
            "No text found in the PDF. "
            "If it is a scanned resume, please use a text-based PDF instead."
        )

    return text.strip()
