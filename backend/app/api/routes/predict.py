from app.schemas.recommendation import (
    PredictionRequest,
    PredictionResponse,
    Recommendation,
)
from fastapi import APIRouter

router = APIRouter()


@router.post("", response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    recommendation = Recommendation(
        product="credit_card",
        score=0.78,
        reason_codes=["high_travel_spend", "no_existing_credit_card"],
    )
    return PredictionResponse(
        customer_id=request.customer_id, recommendations=[recommendation]
    )
