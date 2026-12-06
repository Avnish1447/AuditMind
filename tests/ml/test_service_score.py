from fastapi.testclient import TestClient

from ml.service.main import app

client = TestClient(app)


def test_score_returns_sorted_recommendations() -> None:
    response = client.post("/score", json={"customer_id": "CUST-1", "features": {}})
    assert response.status_code == 200
    body = response.json()
    scores = [item["score"] for item in body["recommendations"]]
    assert body["customer_id"] == "CUST-1"
    assert scores == sorted(scores, reverse=True)


def test_score_rejects_out_of_range_feature() -> None:
    response = client.post(
        "/score", json={"customer_id": "CUST-1", "features": {"travel_share": 1.5}}
    )
    assert response.status_code == 422
