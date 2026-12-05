"""
Speech-to-text via Gemini for the frontend mic button.

Accepts short browser recordings (webm/ogg/mp4/wav) and returns plain transcript text.
"""

import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# Same family as the chat model; audio understanding works on flash.
TRANSCRIBE_MODEL = os.environ.get("GEMINI_TRANSCRIBE_MODEL", "gemini-3.6-flash")

_client: Optional[genai.Client] = None


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY is not set")
        _client = genai.Client(api_key=api_key)
    return _client


def transcribe_audio(audio_bytes: bytes, mime_type: str, language: Optional[str] = None) -> str:
    """
    Transcribe spoken audio to text.

    language: human-readable name from the frontend (e.g. "Hindi", "Tamil").
    """
    if not audio_bytes:
        raise ValueError("Empty audio payload")

    # Browsers often send "audio/webm;codecs=opus" — keep the base type for Gemini.
    clean_mime = (mime_type or "audio/webm").split(";")[0].strip() or "audio/webm"

    lang_hint = ""
    if language and language.strip() and language.lower() not in ("en", "english"):
        lang_hint = (
            f" The speaker is using {language}. "
            f"Transcribe in that language's script (do not translate to English)."
        )

    prompt = (
        "Transcribe the speech in this audio exactly. "
        "Return only the transcript text — no quotes, labels, or commentary. "
        "If there is no clear speech, return an empty string."
        f"{lang_hint}"
    )

    client = _get_client()
    audio_part = types.Part.from_bytes(data=audio_bytes, mime_type=clean_mime)

    response = client.models.generate_content(
        model=TRANSCRIBE_MODEL,
        contents=[prompt, audio_part],
    )

    text = (response.text or "").strip()
    # Strip accidental wrapping quotes from the model
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("\"", "'"):
        text = text[1:-1].strip()
    return text
