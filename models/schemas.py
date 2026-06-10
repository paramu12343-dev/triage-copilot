from pydantic import BaseModel, Field
from typing import Optional


class PatientInput(BaseModel):
    message: str = Field(
        ...,
        description="Latest user message"
    )

    summary: Optional[str] = Field(
        default="",
        description="Conversation summary"
    )

    question_count: int = Field(
        default=0,
        description="Number of follow-up questions already asked"
    )


class EmergencyResponse(BaseModel):
    is_emergency: bool
    matched_flag: Optional[str] = None
    score: float


class TriageResponse(BaseModel):
    status: str
    care_level: Optional[str] = None
    reply: str

    matched_flag: Optional[str] = None
    score: Optional[float] = None

    updated_summary: Optional[str] = None
    reasoning: Optional[list[str]] = None