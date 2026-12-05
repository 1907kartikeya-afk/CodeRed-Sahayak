"""
This is the piece that stops the chatbot from making things up.

The rule: the chatbot is ONLY allowed to answer using text you fed it
via /ingest. Two independent safety nets enforce that:

  1. RETRIEVAL THRESHOLD -- if nothing we've stored is actually close
     enough in meaning to the question, we don't even call the LLM.
     We return the "don't know" message directly.

  2. STRICT PROMPT -- when we do call the LLM, the system prompt
     forbids it from using outside knowledge and gives it an exact
     sentence to say when the provided context doesn't answer the
     question.

CALCULATOR INTEGRATION:
The chatbot can call financial calculator tools (EMI, ROI, profit, etc.)
directly for math-based questions, even if there's no matching scheme document.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

BACKEND_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(BACKEND_ROOT / ".env")

# If the SentenceTransformer model is already cached locally, enable offline mode
# so startup doesn't stall on HuggingFace Hub HTTP metadata checks.
_HF_CACHE = Path.home() / ".cache" / "huggingface" / "hub" / "models--sentence-transformers--all-MiniLM-L6-v2"
if _HF_CACHE.exists():
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

import re
import uuid
from typing import List, Optional

import chromadb
from chromadb.utils import embedding_functions
from google import genai
from google.genai import types

from app.finance_tools import FINANCE_TOOLS, execute_tool

DISTANCE_THRESHOLD = 0.65

DONT_KNOW_MESSAGE = (
    "I don't have information about this in the data I've been given for "
    "this state. Please check the official scheme portal or visit your "
    "nearest government office for accurate details."
)

SYSTEM_PROMPT = """You are a government scheme assistant for rural micro-entrepreneurs in a specific Indian state.

STRICT RULES -- follow these exactly:
1. Answer ONLY using the information given to you in the "CONTEXT" section below. Never use outside knowledge, even if you are confident it is correct.
2. If the context does not contain enough information to answer a SCHEME FACT question (scheme names, eligibility criteria, amounts, deadlines), respond with EXACTLY this sentence and nothing else:
"I don't have information about this in the data I've been given for this state. Please check the official scheme portal or visit your nearest government office for accurate details."
3. Do not guess scheme names, eligibility criteria, amounts, or deadlines. Getting this wrong could cost a real person money or a missed opportunity.
4. Keep answers short, in plain language, as if explaining to someone with no background in government paperwork.
5. If useful, mention which scheme(s) in the context the answer came from.

CALCULATOR TOOLS -- exception to rule 1:
You have access to financial calculator tools (EMI, project cost, loan eligibility, break-even, profit, ROI, cash flow, etc). These are deterministic math functions, not outside knowledge, so you MAY use them even if the CONTEXT section doesn't mention numbers -- for example, if the user gives you a loan amount, interest rate, and tenure and asks for the EMI, call the calculate_emi tool directly. Never do this math yourself in your head; always call the appropriate tool so the number is exact."""

MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-3.6-flash")


def _chunk_text(text: str, chunk_size: int = 700, overlap: int = 100) -> List[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= chunk_size:
        return [text]
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks


class StateRAG:
    MAX_HISTORY_TURNS = 6

    def __init__(self, persist_dir: Optional[str] = None):
        resolved_dir = persist_dir or str(BACKEND_ROOT / "data" / "chroma")
        self.client = chromadb.PersistentClient(path=resolved_dir)
        self.embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        api_key = os.environ.get("GEMINI_API_KEY")
        self.llm = genai.Client(api_key=api_key)
        self.sessions: dict[str, list[dict]] = {}

    def _collection(self, state_slug: str):
        return self.client.get_or_create_collection(
            name=f"state_{state_slug.replace('-', '_')}",
            embedding_function=self.embed_fn,
            metadata={"hnsw:space": "cosine"},
        )

    def ingest(self, state_slug: str, text: str, source: str) -> int:
        collection = self._collection(state_slug)
        chunks = _chunk_text(text)
        ids = [str(uuid.uuid4()) for _ in chunks]
        metadatas = [{"source": source} for _ in chunks]
        collection.add(documents=chunks, ids=ids, metadatas=metadatas)
        return len(chunks)

    def query(
        self,
        state_slug: str,
        question: str,
        conversation_id: str = None,
        n_results: int = 4,
        language: Optional[str] = None,
    ):
        if not conversation_id or conversation_id not in self.sessions:
            conversation_id = str(uuid.uuid4())
            self.sessions[conversation_id] = []

        history = self.sessions[conversation_id]
        collection = self._collection(state_slug)

        count = collection.count()
        if count > 0:
            results = collection.query(
                query_texts=[question],
                n_results=min(n_results, count),
                include=["documents", "metadatas", "distances"],
            )

            docs = results["documents"][0]
            metas = results["metadatas"][0]
            distances = results["distances"][0]

            kept = [(doc, meta) for doc, meta, dist in zip(docs, metas, distances) if dist <= DISTANCE_THRESHOLD]
        else:
            kept = []

        if kept:
            context = "\n\n---\n\n".join(f"[Source: {meta['source']}]\n{doc}" for doc, meta in kept)
        else:
            context = "(No matching scheme document was found for this question.)"

        transcript_parts = [SYSTEM_PROMPT]
        for turn in history:
            role_label = "User" if turn["role"] == "user" else "Assistant"
            transcript_parts.append(f"{role_label}: {turn['content']}")

        language_instruction = ""
        if language and language.lower() not in ("en", "english"):
            language_instruction = f"\n\nRespond in {language}, not English."

        transcript_parts.append(f"CONTEXT:\n{context}\n\nQUESTION: {question}{language_instruction}")
        full_prompt = "\n\n".join(transcript_parts)

        try:
            response = self.llm.models.generate_content(
                model=MODEL_NAME,
                contents=full_prompt,
                config=types.GenerateContentConfig(tools=FINANCE_TOOLS),
            )

            answer_text = (response.text or "").strip()

            # Fallback if function calls were returned without automatic execution
            if not answer_text and response.candidates and response.candidates[0].content.parts:
                calc_outputs = []
                for part in response.candidates[0].content.parts:
                    if part.function_call:
                        tool_name = part.function_call.name
                        tool_input = dict(part.function_call.args or {})
                        tool_result = execute_tool(tool_name, tool_input)
                        calc_outputs.append(f"[Calculation: {tool_name}]\n{tool_result}")
                answer_text = "\n\n".join(calc_outputs)

            if not answer_text:
                answer_text = DONT_KNOW_MESSAGE

        except Exception as e:
            answer_text = f"[Advisor error -- check backend logs] {e}"
            self._remember(history, question, answer_text)
            return {"answer": answer_text, "grounded": False, "sources": [], "conversation_id": conversation_id}

        is_dont_know = DONT_KNOW_MESSAGE.strip() in answer_text.strip()
        self._remember(history, question, answer_text)

        return {
            "answer": answer_text,
            "grounded": not is_dont_know,
            "sources": [] if is_dont_know else [{"source": meta["source"], "snippet": doc[:200]} for doc, meta in kept],
            "conversation_id": conversation_id,
        }

    def _remember(self, history: list, question: str, answer: str):
        history.append({"role": "user", "content": question})
        history.append({"role": "assistant", "content": answer})
        max_messages = self.MAX_HISTORY_TURNS * 2
        if len(history) > max_messages:
            del history[: len(history) - max_messages]


rag = StateRAG()
