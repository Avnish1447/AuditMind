from collections.abc import Mapping
from typing import Any, Protocol


class Agent(Protocol):
    """Contract every recommendation agent should converge on.

    Agents consume customer-level features (see ml.service.schemas.CustomerFeatures)
    and return a flat dict of signals. Time-series work belongs in feature engineering,
    not inside the agent. Missing values arrive as None and must not raise.
    """

    name: str

    def score(self, features: Mapping[str, Any]) -> dict[str, Any]: ...
