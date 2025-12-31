import io
import pdfplumber
import fitz  # pymupdf
from docx import Document

def extract_text_from_pdf(file_bytes: bytes) -> str:
    # Essai 1: pdfplumber
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            text = "\n".join((p.extract_text() or "") for p in pdf.pages)
        if text.strip():
            return text
    except Exception:
        pass

    # Essai 2: PyMuPDF
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    return "\n".join(page.get_text("text") for page in doc)

def extract_text_from_docx(file_bytes: bytes) -> str:
    doc = Document(io.BytesIO(file_bytes))
    return "\n".join(p.text for p in doc.paragraphs)

def extract_text(file_bytes: bytes, filename: str, content_type: str) -> str:
    fn = (filename or "").lower()
    ct = (content_type or "").lower()

    if fn.endswith(".pdf") or "pdf" in ct:
        return extract_text_from_pdf(file_bytes)

    if fn.endswith(".docx") or "word" in ct or "officedocument" in ct:
        return extract_text_from_docx(file_bytes)

    raise ValueError("Format non supporté. Utilisez PDF ou DOCX.")
