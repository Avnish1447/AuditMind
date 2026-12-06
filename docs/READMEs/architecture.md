# Technical Architecture

## Services

| Service | Stack | Responsibility |
| --- | --- | --- |
| Frontend | Next.js (App Router), TypeScript, Tailwind | RM dashboard. Talks only to the Spring backend. |
| Backend | Spring Boot 3, Java 21, JPA, Flyway, Postgres | Public REST API, customer data, recommendation and feedback persistence. Calls the ML service. |
| ML service | Python 3.12, FastAPI, pandas, CatBoost | Stateless `/score` and `/explain`. No database access. |

Design decisions:

- **The ML service is stateless.** Spring loads a customer's features from Postgres and sends them in the `/score` request. This keeps the ML side easy to test and swap, and means only one service owns the database.
- **Spring owns identity.** Recommendation ids are generated and stored by Spring; the ML service never sees them.
- **Contracts are versioned in this repo.** `ml/service/schemas.py` and [api_reference.md](api_reference.md) are the source of truth. Changing either means changing both, plus the Spring DTOs, in one PR.

## ML Layer

1. **Feature engineering** (`ml/feature_engineering`): transactions + customer profile -> customer-level features.
2. **Eligibility rules**: hard business rules (age, income, existing holdings) filter products before scoring.
3. **Scoring**: CatBoost is the primary model (tabular, categorical-friendly). Logistic Regression is the baseline every model must beat. TabPFN, XGBoost and LightGBM are optional (`ml/requirements-extra.txt`).
4. **Agents** (`ml/agents`): each agent owns one signal (spending trend, life stage, financial capability, opportunity). They converge on the `Agent` protocol in `ml/agents/base.py`.
5. **Ranking** (`ml/ranking`): orders eligible products by score, with business priority as tie-breaker.
6. **Reason codes**: each recommendation carries machine-readable reasons (e.g. `high_travel_spend`). SHAP is the planned source.

## LLM Layer

The LLM **only rewords reason codes** into an explanation and RM pitch. It must not introduce facts that are not in the reason codes. A deterministic template (`llm/templates.py`) is the default and the fallback when no API key is configured or the provider fails.

Providers: Groq (LLaMA / Mixtral, free tier) and Hugging Face open models (local). RAG (`llm/rag`) is deferred.

## Data

PostgreSQL only. Training data comes from a seeded synthetic generator because no public dataset has product-uptake labels; see [synthetic_data_spec.md](synthetic_data_spec.md). The Kaggle datasets are used only for realism checks of the transaction feature pipeline.

## Hosting targets

Backend and ML: Render / Railway. Frontend: Vercel. LLM: Groq or local.

## Out of MVP scope (see roadmap)

Multi-armed bandits, retraining from feedback, conversational Q&A, RAG, MongoDB.
