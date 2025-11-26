# Multi Datasource Text Loader

This project provides a unified way to load text from multiple data sources:

- `.txt`, `.md`, `.log` (plain text)
- `.pdf`
- `.docx` (and simple `.doc` fallback)
- `.xlsx`, `.xls` (one document per sheet)
- `.png`, `.jpg`, `.jpeg` (via OCR)

It also includes optional integration with **Vertex AI Gemini 1.5 Flash** to summarize loaded text.

## Features

- Unified `DocumentLoader` that dispatches based on file extension.
- Extensible: add new loaders for other formats (HTML, JSON, etc.).
- Examples:
  - `run_load_and_print.py` – load and inspect extracted text.
  - `run_summarize_loaded_text.py` – load text then summarize via Gemini Flash.

---

## Installation

### 1. Clone and install

```bash
git clone <your-repo-url> multi-datasource-loader
cd multi-datasource-loader

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -e .
```

### 2. Dependencies

The `pyproject.toml` includes:

- `python-docx` for `.docx`
- `PyPDF2` for `.pdf`
- `openpyxl` for `.xlsx`
- `pillow` + `pytesseract` for image OCR
- `google-cloud-aiplatform` for optional Gemini usage

You must also have [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed on your system for image OCR to work:

- macOS (Homebrew):

  ```bash
  brew install tesseract
  ```

- Ubuntu/Debian:

  ```bash
  sudo apt-get install tesseract-ocr
  ```

---

## Basic usage

### Load and print text from various files

Put some files into the `data/` directory, for example:

- `data/sample.txt`
- `data/report.pdf`
- `data/spec.docx`
- `data/sheet.xlsx`
- `data/scan.png`

Then run:

```bash
python examples/run_load_and_print.py
```

You should see:

- Each logical `LoadedDocument` (Excel sheets produce multiple documents).
- Metadata per document.
- First 500 characters of extracted text.

---

## Optional: Summarize with Gemini 1.5 Flash

To use Gemini, you need:

- `google-cloud-aiplatform` installed (already in `pyproject.toml`).
- A GCP project with Vertex AI enabled.
- Valid credentials (e.g. `gcloud auth application-default login`).
- Environment variables:

```bash
export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"
export GOOGLE_CLOUD_LOCATION="us-central1"  # or your region
```

Then run:

```bash
python examples/run_summarize_loaded_text.py
```

This will:

1. Load a set of documents from `data/`.
2. Concatenate their extracted text (with markers).
3. Call Gemini Flash to produce a structured summary.

---

## Extending

### Add a new file type

1. Create a new loader in `src/datasources/loaders_<type>.py` that returns one or more `LoadedDocument`.
2. Register it in `DocumentLoader._handlers` in `src/datasources/loader.py`.

Example: HTML loader

```python
# src/datasources/loaders_html.py
from datasources.loader import LoadedDocument
from bs4 import BeautifulSoup

def load_html(path: str) -> LoadedDocument:
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(text, "html.parser")
    clean = soup.get_text(separator="\n")
    return LoadedDocument(path=path, text=clean, meta={"type": "html"})
```

Then in `DocumentLoader.__init__`:

```python
from datasources.loaders_html import load_html

self._handlers[".html"] = self._wrap_single(load_html)
self._handlers[".htm"] = self._wrap_single(load_html)
```

---

## License

MIT (or choose what fits your project).