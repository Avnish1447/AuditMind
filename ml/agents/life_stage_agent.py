from typing import Any


class LifeStageAgent:
    """Classifies a customer's likely life stage from demographic and banking behavior."""

    def predict(self, features: dict[str, Any]) -> dict[str, Any]:
        # TODO: replace rules with a trained classification model.
        age = int(features.get("age", 0) or 0)
        if age < 30:
            label = "early_career"
        elif age < 50:
            label = "family_growth"
        else:
            label = "wealth_preservation"
        return {"life_stage": label, "confidence": 0.55}
