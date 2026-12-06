from fastapi.testclient import TestClient

from llm.templates import render_template_explanation
from ml.service.main import app


def test_template_uses_only_known_reason_codes() -> None:
    explanation, _ = render_template_explanation(
        "credit_card", 0.78, ["high_travel_spend", "made_up_code"]
    )
    assert "78%" in explanation
    assert "spends heavily on travel" in explanation
    assert "made_up_code" not in explanation


def test_template_without_reasons_still_renders() -> None:
    explanation, pitch = render_template_explanation("term_deposit", 0.4, [])
    assert "40%" in explanation
    assert pitch


def test_explain_endpoint_reports_template_source() -> None:
    response = TestClient(app).post(
        "/explain",
        json={
            "customer_id": "CUST-1",
            "product": "credit_card",
            "score": 0.78,
            "reason_codes": ["high_travel_spend"],
        },
    )
    assert response.status_code == 200
    assert response.json()["source"] == "template"
