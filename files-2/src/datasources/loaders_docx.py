from __future__ import annotations
from datasources.loader import LoadedDocument
import docx  # from python-docx


def load_docx(path: str) -> LoadedDocument:
    """Load text from a .docx (and simple .doc fallback) using python-docx."""
    document = docx.Document(path)
    text = "\n".join(p.text for p in document.paragraphs)
    return LoadedDocument(path=path, text=text, meta={"type": "docx"})