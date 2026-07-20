from typing import Any


class OpportunityDetectionAgent:
    """Ranks product opportunities from model scores, business rules, and customer context."""

    def predict(self, features: dict[str, Any]) -> list[dict[str, Any]]:
        # TODO: replace score composition with a learned ranking model.
        opportunities = [
            {
                "product": "credit_card",
                "score": 0.78,
                "reason_codes": ["high_travel_spend"],
            },
            {
                "product": "term_deposit",
                "score": 0.42,
                "reason_codes": ["cash_balance"],
            },
        ]
        return sorted(opportunities, key=lambda item: item["score"], reverse=True)
