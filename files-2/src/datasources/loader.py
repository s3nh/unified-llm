from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional, Dict, Callable
import pathlib

from datasources.loaders_txt import load_text_like
from datasources.loaders_pdf import load_pdf
from datasources.loaders_docx import load_docx
from datasources.loaders_xlsx import load_xlsx
from datasources.loaders_image_ocr import load_image_ocr


@dataclass
class LoadedDocument:
    """Represents text loaded from some data source."""
    path: str              # original path or identifier
    text: str              # extracted text
    meta: Optional[dict] = None  # optional metadata (sheet name, page, etc.)


class DocumentLoader:
    """Unified loader for multiple file types (.txt, .pdf, .docx, .xlsx, .png, ...)."""

    def __init__(self):
        # map extension -> loader function(path) -> List[LoadedDocument]
        self._handlers: Dict[str, Callable[[str], List[LoadedDocument]]] = {
            ".txt": self._wrap_single(load_text_like),
            ".md": self._wrap_single(load_text_like),
            ".log": self._wrap_single(load_text_like),
            ".pdf": self._wrap_single(load_pdf),
            ".docx": self._wrap_single(load_docx),
            ".doc": self._wrap_single(load_docx),   # simple fallback
            ".xlsx": load_xlsx,                     # returns multiple docs: one per sheet
            ".xls": load_xlsx,                      # optional
            ".png": self._wrap_single(load_image_ocr),
            ".jpg": self._wrap_single(load_image_ocr),
            ".jpeg": self._wrap_single(load_image_ocr),
        }

    def _wrap_single(self, fn):
        """Wrap a function that returns a single LoadedDocument into list-returning form."""
        def wrapper(path: str):
            return [fn(path)]
        return wrapper

    def load_one(self, path: str) -> List[LoadedDocument]:
        """Load a single path, may result in multiple LoadedDocument (e.g. multi-sheet Excel)."""
        ext = pathlib.Path(path).suffix.lower()
        handler = self._handlers.get(ext)
        if handler is None:
            # default: try text-like read
            return [load_text_like(path)]
        return handler(path)

    def load_many(self, paths: List[str]) -> List[LoadedDocument]:
        docs: List[LoadedDocument] = []
        for p in paths:
            docs.extend(self.load_one(p))
        return docs