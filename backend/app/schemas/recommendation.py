from typing import Any

from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    customer_id: str = Field(..., examples=["CUST-1001"])
    features: dict[str, Any] = Field(default_factory=dict)


class Recommendation(BaseModel):
    product: str
    score: float = Field(..., ge=0.0, le=1.0)
    reason_codes: list[str] = Field(default_factory=list)


class PredictionResponse(BaseModel):
    customer_id: str
    recommendations: list[Recommendation]
