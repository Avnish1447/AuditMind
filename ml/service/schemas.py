"""Wire contract of the ML service. The Spring backend is the only caller.

Changing a field here is a breaking change: update docs/READMEs/api_reference.md
and the Spring DTOs in the same pull request.
"""

from pydantic import BaseModel, Field


class CustomerFeatures(BaseModel):
    """Customer-level features. Every field is optional; agents must handle None."""

    age: int | None = Field(default=None, ge=0, le=120)
    annual_income: float | None = Field(default=None, ge=0)
    monthly_debt: float | None = Field(default=None, ge=0)
    avg_monthly_balance: float | None = Field(default=None, ge=0)
    tenure_months: int | None = Field(default=None, ge=0)
    monthly_spend: float | None = Field(default=None, ge=0)
    travel_share: float | None = Field(default=None, ge=0, le=1)
    dining_share: float | None = Field(default=None, ge=0, le=1)
    spend_trend: float | None = None
    existing_products: list[str] = Field(default_factory=list)


class ScoreRequest(BaseModel):
    customer_id: str = Field(..., examples=["CUST-1001"])
    features: CustomerFeatures = Field(default_factory=CustomerFeatures)


class ScoredProduct(BaseModel):
    product: str = Field(..., examples=["credit_card"])
    score: float = Field(..., ge=0.0, le=1.0)
    reason_codes: list[str] = Field(default_factory=list)


class ScoreResponse(BaseModel):
    customer_id: str
    recommendations: list[ScoredProduct]  # sorted by score, descending


class ExplainRequest(BaseModel):
    customer_id: str
    product: str = Field(..., examples=["credit_card"])
    score: float = Field(..., ge=0.0, le=1.0)
    reason_codes: list[str] = Field(default_factory=list)


class ExplainResponse(BaseModel):
    customer_id: str
    explanation: str
    pitch: str
    source: str = Field(
        ..., examples=["template"], description="template | groq | huggingface"
    )
