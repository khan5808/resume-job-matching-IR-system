# Information Retrieval Project - extract_pdf.py

# Imports
import io
import pymupdf
from pypdf import PdfReader

def read_pdf(file) -> str:
    text = ""

    file_data = file.getvalue()
    with pymupdf.open(stream=file_data, filetype="pdf") as doc:
        text = "\n".join(page.get_text("text", sort=True) for page in doc)
    if len(text.strip()) < 50:
        text = "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(file_data)))

    return text