
from typing import Tuple
from pypdf import PdfReader
from io import BytesIO

def extract_pdf_text(data: bytes) -> Tuple[str, str]:
    """Return (text, kind). kind='pdf'"""
    try:
        reader = PdfReader(BytesIO(data))
        text = []
        for page in reader.pages:
            t = page.extract_text() or ""
            text.append(t)
        return ("\n".join(text), "pdf")
    except Exception as e:
        return ("", "pdf")
