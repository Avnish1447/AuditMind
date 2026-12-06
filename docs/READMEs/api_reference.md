# API Reference

Two APIs exist. The **public API** (Spring Boot, port 8080) is what the frontend calls. The **internal ML API** (FastAPI, port 8001) is called only by Spring. Field names are `snake_case` on the ML API and `camelCase` on the public API.

## Public API (Spring Boot) - `/api/v1`

Status: contract only, not implemented. Backend issues implement it.

| Method | Path | Description |
| --- | --- | --- |
| GET | `/health` | Liveness. `{"status": "ok"}` |
| GET | `/customers?page=&size=&q=` | Paged customer list for the RM |
| GET | `/customers/{customerId}` | Profile plus current product holdings |
| POST | `/customers/{customerId}/recommendations` | Score the customer via the ML service, store and return ranked recommendations |
| GET | `/customers/{customerId}/recommendations` | History of stored recommendations |
| POST | `/recommendations/{id}/explanation` | Get explanation and pitch for one recommendation |
| POST | `/recommendations/{id}/feedback` | Record the RM outcome |

`Recommendation`:

```json
{
  "id": 42,
  "customerId": "CUST-1001",
  "product": "credit_card",
  "score": 0.78,
  "reasonCodes": ["high_travel_spend", "no_existing_credit_card"],
  "createdAt": "2026-01-01T10:00:00Z"
}
```

Feedback request: `{"outcome": "ACCEPTED" | "REJECTED" | "DEFERRED", "notes": "optional"}` -> `202 Accepted`.

Errors use RFC 7807 problem JSON (`application/problem+json`). If the ML service is down, Spring returns `503`.

## Internal ML API (FastAPI) - port 8001

Schemas live in `ml/service/schemas.py`; interactive docs at `/docs`.

### `GET /health` -> `{"status": "ok"}`

### `POST /score`

```json
{
  "customer_id": "CUST-1001",
  "features": {
    "age": 34,
    "annual_income": 800000,
    "monthly_debt": 12000,
    "avg_monthly_balance": 90000,
    "monthly_spend": 52000,
    "travel_share": 0.31,
    "dining_share": 0.12,
    "spend_trend": 0.08,
    "existing_products": ["savings"]
  }
}
```

Response: `recommendations` sorted by `score` descending, each with `product`, `score` in [0, 1] and `reason_codes`. Every feature is optional; out-of-range values return `422`.

### `POST /explain`

Request: `customer_id`, `product`, `score`, `reason_codes`. Response: `explanation`, `pitch`, and `source` (`template`, `groq` or `huggingface`).

## Reason codes

Shared vocabulary between ML, Spring and the UI. Current codes: `high_travel_spend`, `no_existing_credit_card`, `cash_balance`. Add new codes in `llm/templates.py` (text) and here.
