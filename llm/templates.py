"""Deterministic fallback explanations built only from model-provided reason codes.

The LLM may reword these, but must never add facts that are not in reason_codes.
"""

REASON_TEXT: dict[str, str] = {
    "high_travel_spend": "spends heavily on travel",
    "no_existing_credit_card": "has no credit card with us yet",
    "cash_balance": "keeps a high idle cash balance",
}

PRODUCT_PITCH: dict[str, str] = {
    "credit_card": "Position the card around travel rewards, fee transparency, and easy activation.",
    "term_deposit": "Position the deposit around guaranteed returns on idle cash, with flexible tenures.",
    "personal_loan": "Position the loan around a clear EMI, transparent fees, and fast disbursal.",
}

DEFAULT_PITCH = (
    "Lead with the customer's needs, then explain the product benefits and costs."
)


def render_template_explanation(
    product: str, score: float, reason_codes: list[str]
) -> tuple[str, str]:
    """Return (explanation, pitch). Unknown reason codes are skipped, never invented."""
    product_label = product.replace("_", " ")
    reasons = [REASON_TEXT[code] for code in reason_codes if code in REASON_TEXT]
    because = f" because the customer {' and '.join(reasons)}" if reasons else ""
    explanation = f"The model rates a {product_label} at {round(score * 100)}% likelihood{because}."
    return explanation, PRODUCT_PITCH.get(product, DEFAULT_PITCH)
