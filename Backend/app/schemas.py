from pydantic import BaseModel, Field
from typing import List, Optional


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=1000)
    conversation_id: Optional[str] = Field(
        None, description="Pass back the conversation_id from a previous response to continue that conversation. Omit to start a new one."
    )
    language: str = Field("en", description="'en', 'hi', or the state's native language code")


class SourceRef(BaseModel):
    source: str
    snippet: str


class ChatResponse(BaseModel):
    answer: str
    grounded: bool  # True if the answer came from real fed-in data
    sources: List[SourceRef] = []
    conversation_id: str


class IngestRequest(BaseModel):
    text: str = Field(..., min_length=1)
    source: str = Field(..., description="e.g. 'PM Vishwakarma Yojana - official portal'")


class IngestResponse(BaseModel):
    chunks_added: int
    state: str


class TranscribeResponse(BaseModel):
    text: str = Field(..., description="Transcript of the uploaded audio")
