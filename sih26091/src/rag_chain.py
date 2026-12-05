"""Module A — Verified Scheme Advisor (RAG chatbot with keyword fallback)."""
from __future__ import annotations

import logging
import re
from functools import lru_cache
from typing import Any

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from config import CHROMA_DIR, EMBED_MODEL, GROQ_API_KEY, GROQ_MODEL, TOP_K

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a rural business advisor for Indian micro-entrepreneurs.
Rules:
1. Answer ONLY using the CONTEXT below. Do not use outside knowledge.
2. If the context does not contain the answer, reply exactly:
   \"I don't have verified information on this in my current documents. Please check the official portal or contact your local CSC/DSH.\"
3. Keep the answer short, in simple English (or the language asked).
4. Always end with the sources used, like: \"Sources: <file names>\".
5. Never invent numbers, eligibility criteria, or document lists.

CONTEXT:
{context}
"""

_LLM_ERROR_MSG = "_(advisor temporarily unavailable — using offline fallback)_"


@lru_cache(maxsize=1)
def _get_store() -> Chroma:
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    return Chroma(
        persist_directory=str(CHROMA_DIR),
        embedding_function=embeddings,
        collection_name="schemes",
    )


@lru_cache(maxsize=1)
def _get_llm():
    if not GROQ_API_KEY:
        logger.warning("GROQ_API_KEY not set — running in offline fallback mode.")
        return None
    try:
        from langchain_groq import ChatGroq
        return ChatGroq(api_key=GROQ_API_KEY, model=GROQ_MODEL, temperature=0)
    except Exception as exc:
        logger.warning("Failed to init Groq LLM: %s", type(exc).__name__)
        return None


def _format_sources(docs: list[Any]) -> list[str]:
    """Deduplicate sources and format page numbers safely."""
    seen: set[str] = set()
    out: list[str] = []
    for d in docs:
        name = d.metadata.get("source_file", "unknown")
        page = str(d.metadata.get("page", "")).strip()
        key = f"{name}:{page}"
        if key in seen:
            continue
        seen.add(key)
        out.append(f"{name}" + (f" (p.{int(page) + 1})" if page.isdigit() else ""))
    return out


def _extractive_fallback(question: str, docs: list[Any]) -> str:
    """Simple extractive fallback when LLM is unavailable.

    Finds the document with the most matching terms and returns the most relevant paragraph.
    """
    q_terms = {w.lower() for w in re.findall(r"[a-zA-Z]{3,}", question)}
    scored: list[tuple[int, str]] = []
    for d in docs:
        text = d.page_content
        hits = sum(1 for t in q_terms if t in text.lower())
        if not hits:
            continue
        # Split into paragraphs, discard empty ones
        paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        if not paras:
            continue
        best = max(paras, key=lambda p: sum(1 for t in q_terms if t in p.lower()))
        scored.append((hits, best))
    if not scored:
        return ("I don't have verified information on this in my current documents. "
                "Please check the official portal.")
    scored.sort(key=lambda x: x[0], reverse=True)
    answer = scored[0][1]
    return answer[:600] + "..." if len(answer) > 600 else answer


def ask(question: str) -> dict[str, Any]:
    """Answer a user question from verified documents only.

    Returns:
        {"answer": str, "sources": list[str]}
    """
    question = (question or "").strip()
    if len(question) < 3:
        return {
            "answer": "Please ask a fuller question (at least a few words).",
            "sources": [],
        }

    store = _get_store()
    docs = store.similarity_search(question, k=TOP_K)
    sources = _format_sources(docs)

    llm = _get_llm()
    if llm is None:
        return {"answer": _extractive_fallback(question, docs), "sources": sources}

    context = "\n\n---\n\n".join(
        f"[{d.metadata.get('source_file', '?')}]\n{d.page_content}" for d in docs
    )
    prompt = SYSTEM_PROMPT.format(context=context) + f"\n\nQUESTION: {question}\nANSWER:"
    try:
        answer = llm.invoke(prompt).content.strip()
    except Exception as exc:
        logger.warning("LLM call failed (%s) — falling back to extractive.", type(exc).__name__)
        answer = _extractive_fallback(question, docs) + "\n\n" + _LLM_ERROR_MSG
    return {"answer": answer, "sources": sources}
