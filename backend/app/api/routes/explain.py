from app.schemas.explanation import ExplanationRequest, ExplanationResponse
from fastapi import APIRouter

router = APIRouter()


@router.post("", response_model=ExplanationResponse)
def explain(request: ExplanationRequest) -> ExplanationResponse:
    explanation = (
        "The customer shows strong travel spending and no current credit card relationship, "
        "which makes a travel rewards card a relevant next offer."
    )
    pitch = "Position the card around travel rewards, fee transparency, and easy activation."
    return ExplanationResponse(
        customer_id=request.customer_id,
        explanation=explanation,
        pitch=pitched_text(pitch),
    )


def pitched_text(text: str) -> str:
    return text
