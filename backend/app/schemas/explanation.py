from pydantic import BaseModel, Field


class ExplanationRequest(BaseModel):
    customer_id: str
    recommendation: str = Field(..., examples=["credit_card"])
    probability: float = Field(..., ge=0.0, le=1.0)
    facts: list[str] = Field(default_factory=list)


class ExplanationResponse(BaseModel):
    customer_id: str
    explanation: str
    pitch: str
