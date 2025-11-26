from __future__ import annotations
from datasources.loader import LoadedDocument
import PyPDF2


def load_pdf(path: str) -> LoadedDocument:
    """Load text from a PDF using PyPDF2, with page markers."""
    text_chunks = []
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text() or ""
            text_chunks.append(f"[[PAGE {i+1}]]\n{page_text}\n")
    text = "\n".join(text_chunks)
    return LoadedDocument(path=path, text=text, meta={"type": "pdf", "pages": len(text_chunks)})