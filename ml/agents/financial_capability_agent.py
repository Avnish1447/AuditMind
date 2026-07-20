from typing import Any


class FinancialCapabilityAgent:
    """Uses regression to estimate capacity for loans, cards, deposits, and investments."""

    def predict(self, features: dict[str, Any]) -> dict[str, Any]:
        # TODO: replace simple affordability estimate with trained regression model.
        income = float(features.get("annual_income", 0.0) or 0.0)
        debt = float(features.get("monthly_debt", 0.0) or 0.0) * 12
        disposable_ratio = max((income - debt) / income, 0.0) if income else 0.0
        return {"capability_score": min(disposable_ratio, 1.0)}
