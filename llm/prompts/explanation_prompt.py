def build_explanation_prompt(
    customer_profile: str,
    recommendation: str,
    probability: float,
    context: str | None = None,
) -> str:
    """Build the WHY + RM pitch prompt used by the recommendation explanation layer."""
    context_line = f"\nAdditional context: {context}" if context else ""
    percentage = round(probability * 100)
    return (
        f"Customer {customer_profile}. "
        f"Model predicts {percentage}% probability of {recommendation} uptake. "
        "Explain WHY and suggest how RM should pitch."
        f"{context_line}"
    )


EXAMPLE_PROMPT = build_explanation_prompt(
    customer_profile="earns INR 8L/year, spends heavily on travel, has no credit card",
    recommendation="credit card",
    probability=0.78,
)
