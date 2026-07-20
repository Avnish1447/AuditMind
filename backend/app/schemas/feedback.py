from pydantic import BaseModel


class FeedbackRequest(BaseModel):
    customer_id: str
    recommendation_id: str
    outcome: str
    notes: str | None = None


class FeedbackResponse(BaseModel):
    customer_id: str
    accepted: bool
