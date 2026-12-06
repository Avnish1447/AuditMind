# Roadmap

## MVP (vertical slice)

3 products (credit card, term deposit, personal loan):

> synthetic data -> features -> eligibility rules -> CatBoost score -> ranked list with reason codes -> explanation -> RM dashboard -> feedback saved in Postgres.

Tracked as GitHub issues, grouped by label: `frontend`, `backend`, `ml`, `infra`, `docs`.

## Later

- [ ] Multi-armed bandits for adaptive recommendations
- [ ] Retrain models from RM feedback
- [ ] SHAP-driven reason codes (basic version is in the MVP ML track)
- [ ] Conversational Q&A over recommendations
- [ ] RAG over product and policy documents
- [ ] TabPFN / XGBoost / LightGBM comparison
- [ ] Authentication and RM roles
