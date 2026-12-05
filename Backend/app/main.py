"""
Run with:  uvicorn app.main:app --reload --port 8000

Endpoints:
  GET  /states                      -> list of all 28 states (for your homepage columns)
  POST /states/{slug}/ingest        -> feed scheme text into that state's data
  POST /states/{slug}/chat          -> ask the chatbot a question for that state
  POST /transcribe                  -> speech-to-text for the frontend mic button
"""

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from app.states import STATES, is_valid_state, state_name
from app.schemas import (
    ChatRequest,
    ChatResponse,
    IngestRequest,
    IngestResponse,
    TranscribeResponse,
)
from app.rag_engine import rag
from app.transcribe import transcribe_audio

app = FastAPI(title="Rural Entrepreneur Scheme Advisor API")

# Allow your frontend (running on a different port/domain during dev) to call this API.
# Tighten allow_origins to your real domain before deploying.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_AUDIO_BYTES = 8 * 1024 * 1024  # 8 MB — short mic clips only


@app.get("/states")
def list_states():
    """Powers the 28-column homepage."""
    return STATES


@app.post("/states/{slug}/ingest", response_model=IngestResponse)
def ingest_state_data(slug: str, body: IngestRequest):
    """
    Feed official scheme text into a state's knowledge base.
    Call this once per scheme/document while you're building up the data --
    it's not something end users hit, it's your admin/data-loading step.
    """
    if not is_valid_state(slug):
        raise HTTPException(status_code=404, detail=f"Unknown state slug: {slug}")

    chunks_added = rag.ingest(state_slug=slug, text=body.text, source=body.source)
    return IngestResponse(chunks_added=chunks_added, state=state_name(slug))


@app.post("/states/{slug}/chat", response_model=ChatResponse)
def chat_with_state_bot(slug: str, body: ChatRequest):
    """
    The endpoint your state page's chatbot UI calls. Answers are grounded
    only in whatever was fed in via /ingest for this state -- see
    app/rag_engine.py for exactly how the no-hallucination guarantee works.
    """
    if not is_valid_state(slug):
        raise HTTPException(status_code=404, detail=f"Unknown state slug: {slug}")

    result = rag.query(state_slug=slug, question=body.question, conversation_id=body.conversation_id, language=body.language)
    return ChatResponse(**result)


@app.post("/transcribe", response_model=TranscribeResponse)
async def transcribe_voice(
    file: UploadFile = File(...),
    language: str = Form("English"),
):
    """
    Accepts a short audio recording from the frontend mic and returns a transcript.
    Uses Gemini audio understanding (same API key as the chatbot).
    """
    audio_bytes = await file.read()
    if not audio_bytes:
        raise HTTPException(status_code=400, detail="Empty audio file")
    if len(audio_bytes) > MAX_AUDIO_BYTES:
        raise HTTPException(status_code=413, detail="Audio file too large (max 8 MB)")

    mime = file.content_type or "audio/webm"
    try:
        text = transcribe_audio(audio_bytes, mime_type=mime, language=language)
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Transcription failed: {e}",
        ) from e

    return TranscribeResponse(text=text)


@app.get("/health")
def health():
    return {"status": "ok"}
