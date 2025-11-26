from __future__ import annotations
from datasources.loader import LoadedDocument

from PIL import Image  # pip install pillow
import pytesseract     # pip install pytesseract


def load_image_ocr(path: str) -> LoadedDocument:
    """Load text from an image via Tesseract OCR."""
    image = Image.open(path)
    text = pytesseract.image_to_string(image)
    return LoadedDocument(path=path, text=text, meta={"type": "image_ocr"})