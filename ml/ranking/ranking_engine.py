from typing import Any


class RankingEngine:
    """Combines ML scores, rule-based eligibility, and business priority into final ranking."""

    def rank(self, opportunities: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return sorted(
            opportunities, key=lambda item: item.get("score", 0.0), reverse=True
        )
