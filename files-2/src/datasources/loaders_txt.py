from __future__ import annotations
import pathlib
from datasources.loader import LoadedDocument


def load_text_like(path: str) -> LoadedDocument:
    """Load plain text-like files (.txt, .md, .log, or fallback)."""
    p = pathlib.Path(path)
    text = p.read_text(encoding="utf-8", errors="ignore")
    return LoadedDocument(path=str(p), text=text, meta={"type": "text"})