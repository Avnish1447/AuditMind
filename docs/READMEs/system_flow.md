# System Flow

```mermaid
sequenceDiagram
    participant RM as RM (Next.js)
    participant API as Spring Boot
    participant DB as PostgreSQL
    participant ML as ML service

    RM->>API: POST /api/v1/customers/{id}/recommendations
    API->>DB: load customer features
    API->>ML: POST /score {customer_id, features}
    ML-->>API: ranked products + reason codes
    API->>DB: store recommendations (assign ids)
    API-->>RM: recommendations with ids

    RM->>API: POST /api/v1/recommendations/{id}/explanation
    API->>ML: POST /explain {product, score, reason_codes}
    ML-->>API: explanation + pitch
    API-->>RM: explanation + pitch

    RM->>API: POST /api/v1/recommendations/{id}/feedback
    API->>DB: store outcome
```

Inside the ML service, `/score` runs: features -> eligibility rules -> model scores -> ranking -> reason codes.
