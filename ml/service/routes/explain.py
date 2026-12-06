from fastapi import APIRouter

from llm.templates import render_template_explanation
from ml.service.schemas import ExplainRequest, ExplainResponse

router = APIRouter()


@router.post("", response_model=ExplainResponse)
def explain(request: ExplainRequest) -> ExplainResponse:
    # TODO: route to the Groq / Hugging Face provider when llm_provider is not "template".
    explanation, pitch = render_template_explanation(
        request.product, request.score, request.reason_codes
    )
    return ExplainResponse(
        customer_id=request.customer_id,
        explanation=explanation,
        pitch=pitch,
        source="template",
    )
