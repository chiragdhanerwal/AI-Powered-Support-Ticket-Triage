from datetime import datetime
from pydantic import BaseModel, field_validator


class TicketRequest(BaseModel):
    message: str

    @field_validator("message")
    @classmethod
    def message_must_not_be_empty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Message must not be empty.")
        if len(v) < 5:
            raise ValueError("Message must be at least 5 characters.")
        if len(v) > 5000:
            raise ValueError("Message must not exceed 5000 characters.")
        return v


class TicketResponse(BaseModel):
    id: int
    message: str
    category: str
    priority: str
    is_urgent: bool
    confidence: float
    keywords: list[str]
    signals: list[str]
    created_at: datetime

    model_config = {"from_attributes": True}
