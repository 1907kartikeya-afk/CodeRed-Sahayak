from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

ROOT: Path = Path(__file__).parent
DATA_DIR: Path = ROOT / "data"
DOCS_DIR: Path = DATA_DIR / "docs"
CHROMA_DIR: Path = DATA_DIR / "chroma"
SCHEMES_JSON: Path = DATA_DIR / "schemes.json"

GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "").strip()
GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
EMBED_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE: int = 800
CHUNK_OVERLAP: int = 120
TOP_K: int = 4
