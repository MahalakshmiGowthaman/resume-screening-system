from pypdf import PdfReader


def extract_text_from_pdf(pdf_file):
    """Read every page of a PDF and return its text."""
    reader = PdfReader(pdf_file)
    return "\n".join(page.extract_text() or "" for page in reader.pages)
