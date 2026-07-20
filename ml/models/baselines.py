from typing import Any


class BaselineModelRegistry:
    """Factory for XGBoost, LightGBM, and Logistic Regression baseline models."""

    @staticmethod
    def create(model_name: str) -> Any:
        # TODO: return configured baseline estimators once training data is available.
        supported = {"xgboost", "lightgbm", "logistic_regression"}
        if model_name not in supported:
            raise ValueError(f"Unsupported baseline model: {model_name}")
        return {"name": model_name, "status": "placeholder"}
