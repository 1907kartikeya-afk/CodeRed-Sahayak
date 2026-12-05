"""
Bulk-load scheme documents into the backend without calling the API by hand
for every single file.

Usage:
  1. Get your scheme documents as .txt OR .pdf files -- both work now.
  2. Drop them into: data/raw/<state-slug>/<any-name>.pdf (or .txt)
     e.g. data/raw/rajasthan/pm-vishwakarma.pdf
  3. Run:  python data_loader.py
  4. It walks every state folder and ingests every .txt/.pdf file it finds,
     using the filename (minus extension) as the source label.

This calls the RAG engine directly (not the API), so it works even
before you've started the FastAPI server.
"""

import os
from pathlib import Path
from pypdf import PdfReader
from app.rag_engine import rag
from app.states import is_valid_state

RAW_DIR = str(Path(__file__).resolve().parent / "data" / "raw")


def extract_text(filepath: str) -> str:
    """Reads a .txt or .pdf file and returns its plain text content."""
    if filepath.lower().endswith(".pdf"):
        reader = PdfReader(filepath)
        pages_text = []
        for page in reader.pages:
            page_text = page.extract_text() or ""
            pages_text.append(page_text)
        return "\n".join(pages_text)
    else:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()


def main():
    if not os.path.isdir(RAW_DIR):
        print(f"No {RAW_DIR} folder found. Create it and add state subfolders first.")
        return

    total_files = 0
    for folder in os.listdir(RAW_DIR):
        state_path = os.path.join(RAW_DIR, folder)
        if not os.path.isdir(state_path):
            continue
        state_slug = folder.lower().replace(" ", "-")
        if not is_valid_state(state_slug):
            print(f"Skipping '{folder}' -- not a recognised state slug (check app/states.py)")
            continue

        for filename in os.listdir(state_path):
            if not (filename.lower().endswith(".txt") or filename.lower().endswith(".pdf")):
                continue
            filepath = os.path.join(state_path, filename)

            text = extract_text(filepath)
            if not text.strip():
                print(f"[{state_slug}] {filename} -> SKIPPED (no extractable text -- likely a scanned/image PDF, see note below)")
                continue

            source_label = os.path.splitext(filename)[0].replace("-", " ").replace("_", " ")
            chunks = rag.ingest(state_slug=state_slug, text=text, source=source_label)
            print(f"[{state_slug}] {filename} -> {chunks} chunks added (source: '{source_label}')")
            total_files += 1

    print(f"\nDone. Ingested {total_files} file(s).")
    print("Note: if a PDF was skipped, it's likely a scanned image rather than real text --")
    print("open it and check if you can select/highlight the text with your mouse. If not,")
    print("you'll need to retype that one as a .txt file instead.")


if __name__ == "__main__":
    main()

