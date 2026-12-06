from fastapi import APIRouter

from ml.agents.opportunity_detection_agent import OpportunityDetectionAgent
from ml.ranking.ranking_engine import RankingEngine
from ml.service.schemas import ScoredProduct, ScoreRequest, ScoreResponse

router = APIRouter()


@router.post("", response_model=ScoreResponse)
def score(request: ScoreRequest) -> ScoreResponse:
    # TODO: replace the stub agent output with trained model scores.
    opportunities = OpportunityDetectionAgent().predict(request.features.model_dump())
    ranked = RankingEngine().rank(opportunities)
    return ScoreResponse(
        customer_id=request.customer_id,
        recommendations=[ScoredProduct(**item) for item in ranked],
    )
