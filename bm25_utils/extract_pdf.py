# Information Retrieval Project - extract_pdf.py

"""
Simple function to read and extract the PDF content.
Does NOT work on image scans of PDFs; must be one freshly downloaded (e.g. Google Docs, MS Word -> PDF)
"""

# Imports
import io
import pymupdf
from pypdf import PdfReader

# Constants
MIN_TEXT_LENGTH = 50

def read_pdf(file) -> str:
    text = ""
    file_data = file.getvalue()

    # PyMuPDF Extraction (first try)
    try:
        with pymupdf.open(stream=file_data, filetype="pdf") as doc:
            text = "\n".join(page.get_text("text", sort=True) for page in doc)
    except Exception:
        text = ""

    # pypdf (second try)
    if len(text.strip()) < MIN_TEXT_LENGTH:
        try:
            text = "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(file_data)).pages)
        except Exception:
            text = ""

    return text