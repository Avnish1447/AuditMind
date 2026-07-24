<h1 align="center">
    AuditMind: An AI-Driven Cross-Sell Recommendation System for Intelligent Banking
</h1>


[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A hybrid recommendation system for Relationship Managers (RMs) in banking, combining rule-based logic, ML predictions, and an LLM explanation layer. The system takes raw banking/transaction data, engineers features, runs it through specialized ML agents (spending trend, life stage, financial capability, opportunity detection), ranks opportunities, and produces a natural-language explanation + pitch suggestion for the RM dashboard.

## Architecture

```mermaid
flowchart TD
    A["Raw Banking Data (Postgres)"] --> B["Feature Engineering"]
    B --> C["ML Models (CatBoost etc.)"]
    C --> D["Prediction Scores"]
    D --> E["Ranking Engine"]
    E --> F["LLM Explanation Layer"]
    F --> G["RM Dashboard"]
```

## Tech Stack

| Layer | Technology |
| --- | --- |
| Backend | Python, FastAPI, Pandas, NumPy |
| ML models | CatBoost, TabPFN, XGBoost, LightGBM, Logistic Regression |
| Recommendation | Rule-based + ML prediction + collaborative/content-based ranking |
| AI agents | Spending Trend, Life Stage, Financial Capability, Opportunity Detection |
| LLM | Groq, Hugging Face open models, RAG-ready interface |
| Database | PostgreSQL primary, MongoDB optional |
| Frontend | React + Tailwind, Streamlit fallback |
| Hosting targets | Render, Railway, Supabase, Groq, Hugging Face Spaces, Vercel |

## Quickstart

```bash
git clone https://github.com/VIT-Bhopal-AI-Innovators-Hub/AuditMind.git
cd AuditMind
cp .env.example .env

python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install -r ml/requirements.txt
pip install -r llm/requirements.txt

cd backend
uvicorn app.main:app --reload
```

In another terminal:

```bash
cd frontend/react-app
npm install
npm run dev
```

For a quick Python demo:

```bash
streamlit run frontend/streamlit-app/app.py
```

Local Docker services:

```bash
docker compose up --build
```

## Documentation

- [Architecture](docs/architecture.md)
- [System Flow](docs/system_flow.md)
- [Roadmap](docs/roadmap.md)
- [API Reference](docs/api_reference.md)
- [Data Setup](data/README.md)

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

