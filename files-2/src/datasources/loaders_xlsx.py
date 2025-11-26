from __future__ import annotations
from typing import List
from datasources.loader import LoadedDocument
import openpyxl  # pip install openpyxl


def load_xlsx(path: str) -> List[LoadedDocument]:
    """Load text from an Excel file, one LoadedDocument per sheet."""
    wb = openpyxl.load_workbook(path, data_only=True)
    docs: List[LoadedDocument] = []

    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        rows_text = []
        for row in sheet.iter_rows(values_only=True):
            # join cells in a row with tabs, then join rows with newlines
            row_vals = [str(c) if c is not None else "" for c in row]
            rows_text.append("\t".join(row_vals))
        text = "\n".join(rows_text)

        docs.append(
            LoadedDocument(
                path=f"{path}#{sheet_name}",
                text=text,
                meta={"type": "xlsx", "sheet": sheet_name},
            )
        )

    return docs