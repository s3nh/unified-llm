import asyncio
import pathlib
from typing import List
import os

from datasources.loader import DocumentLoader
from vertex.gemini_flash_client import GeminiFlashClient


async def main():
    base = pathlib.Path(__file__).resolve().parent.parent
    data_dir = base / "data"

    # Adjust these to your actual files
    doc_paths: List[str] = [
        str(data_dir / "report.pdf"),
        str(data_dir / "spec.docx"),
        str(data_dir / "sheet.xlsx"),
    ]

    loader = DocumentLoader()
    docs = loader.load_many(doc_paths)

    # Concatenate text with markers so Gemini can see source boundaries
    combined = []
    for d in docs:
        combined.append(f"=== SOURCE: {d.path} ===\n{d.text}\n")
    all_text = "\n".join(combined)

    client = GeminiFlashClient()  # uses env vars for project/location

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful assistant that summarizes information from multiple sources. "
                "Mention which sources you used when relevant."
            ),
        },
        {
            "role": "user",
            "content": (
                "Summarize the following content in a structured way (sections + bullet points):\n\n"
                f"{all_text}"
            ),
        },
    ]

    resp = await client.generate(messages)
    print(resp["text"])


if __name__ == "__main__":
    # set a default location if not provided
    os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "us-central1")
    asyncio.run(main())