from llm.prompts.explanation_prompt import build_explanation_prompt


def test_explanation_prompt_uses_probability_percentage() -> None:
    prompt = build_explanation_prompt("earns INR 8L/year", "credit card", 0.78)
    assert "78% probability of credit card uptake" in prompt
    assert "Explain WHY" in prompt
