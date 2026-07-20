from typing import Any

import pandas as pd


class SpendingTrendAgent:
    """Builds time-series spending features and predicts changing spend patterns."""

    def predict(self, transactions: pd.DataFrame) -> dict[str, Any]:
        # TODO: replace heuristic with trained time-series feature pipeline.
        if transactions.empty or "amount" not in transactions:
            return {"trend": "unknown", "score": 0.0}

        recent_average = float(transactions["amount"].tail(30).mean())
        overall_average = float(transactions["amount"].mean())
        trend = (
            "increasing" if recent_average > overall_average else "stable_or_decreasing"
        )
        return {
            "trend": trend,
            "score": min(
                abs(recent_average - overall_average) / max(overall_average, 1.0), 1.0
            ),
        }
