from app.schemas.feedback import FeedbackRequest, FeedbackResponse
from fastapi import APIRouter, status

router = APIRouter()


@router.post("", response_model=FeedbackResponse, status_code=status.HTTP_202_ACCEPTED)
def capture_feedback(request: FeedbackRequest) -> FeedbackResponse:
    return FeedbackResponse(customer_id=request.customer_id, accepted=True)
