from __future__ import annotations

import logging
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from config import CHROMA_DIR, CHUNK_OVERLAP, CHUNK_SIZE, DOCS_DIR, EMBED_MODEL

logger = logging.getLogger(__name__)


def load_documents() -> list:
    docs: list = []
    for path in sorted(DOCS_DIR.glob("*")):
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            loader = PyPDFLoader(str(path))
        elif suffix in {".txt", ".md"}:
            loader = TextLoader(str(path), encoding="utf-8")
        else:
            continue
        for d in loader.load():
            d.metadata["source_file"] = path.name
            docs.append(d)
    return docs


def build_vectorstore() -> None:
    """Rebuild the Chroma collection from scratch."""
    docs = load_documents()
    if not docs:
        raise SystemExit(f"No documents in {DOCS_DIR}. Add PDFs/TXTs first.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )
    chunks = splitter.split_documents(docs)
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    # Delete existing collection if present
    try:
        existing = Chroma(
            persist_directory=str(CHROMA_DIR),
            embedding_function=embeddings,
            collection_name="schemes",
        )
        existing.delete_collection()
        logger.info("Deleted existing 'schemes' collection.")
    except Exception:
        logger.info("No existing collection to delete.")

    vs = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
        collection_name="schemes",
    )
    try:
        vs.persist()
    except Exception:
        pass
    logger.info("Indexed %d chunks from %d pages into %s", len(chunks), len(docs), CHROMA_DIR)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    build_vectorstore()
