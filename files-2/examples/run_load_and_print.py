import pathlib
from typing import List

from datasources.loader import DocumentLoader


def main():
    base = pathlib.Path(__file__).resolve().parent.parent
    data_dir = base / "data"

    # Adjust these to your actual files
    doc_paths: List[str] = [
        str(data_dir / "sample.txt"),
        str(data_dir / "notes.md"),
        str(data_dir / "scan.png"),
        str(data_dir / "report.pdf"),
        str(data_dir / "spec.docx"),
        str(data_dir / "sheet.xlsx"),
    ]

    loader = DocumentLoader()
    docs = loader.load_many(doc_paths)

    print(f"Loaded {len(docs)} logical documents.\n")
    for d in docs:
        print("=" * 80)
        print(f"PATH: {d.path}")
        print(f"META: {d.meta}")
        print("\nTEXT (first 500 chars):")
        print(d.text[:500].replace("\n", "\\n"))
        print("\n")


if __name__ == "__main__":
    main()