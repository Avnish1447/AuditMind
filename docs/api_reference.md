# API Reference

Base URL for local development: `http://localhost:8000`

## `GET /health`

Returns service health.

## `POST /predict`

Generates ranked product recommendations.

Request:

```json
{
  "customer_id": "CUST-1001",
  "features": {
    "annual_income": 800000,
    "monthly_travel_spend": 45000
  }
}
```

## `POST /explain`

Generates the explanation and RM pitch for a recommendation.

## `POST /feedback`

Captures RM feedback for future model improvement.

