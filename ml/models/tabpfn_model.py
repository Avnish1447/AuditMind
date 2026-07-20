from typing import Any


class TabPFNFallbackModel:
    """Fallback classifier for small tabular datasets where TabPFN is appropriate."""

    def __init__(self) -> None:
        self.model: Any | None = None

    def fit(self, x_train: Any, y_train: Any) -> "TabPFNFallbackModel":
        # TODO: instantiate and fit TabPFNClassifier for small-data experiments.
        self.model = "tabpfn-placeholder"
        return self

    def predict_proba(self, features: Any) -> list[float]:
        # TODO: delegate to trained TabPFN model.
        return [0.5]
