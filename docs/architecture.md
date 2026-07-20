# Technical Architecture

## Backend

Python is the backend language. The primary libraries are FastAPI, Pandas, and NumPy.

FastAPI provides the API surface for health checks, prediction, explanation, and RM feedback. Pandas and NumPy support ingestion, data transformations, and lightweight feature calculation in service code.

## ML Layer

The primary model is CatBoost: https://catboost.ai/

CatBoost is the first choice because the system primarily works with structured tabular data and categorical values. It is well suited to banking data with mixed numeric and categorical features.

TabPFN is the fallback option when the dataset is small. XGBoost, LightGBM, and Logistic Regression are included as baseline or add-on models.

## Recommendation System

The recommendation system is hybrid:

- Rule-based eligibility and business logic
- ML prediction scores
- Ranking layer

The ranking layer can use collaborative filtering, content-based filtering, and hybrid recommendation approaches.

## AI Agent Layer

Agent and implementation examples:

- Spending Trend Agent: time series plus feature engineering
- Life Stage Agent: classification model
- Financial Capability Agent: regression model
- Opportunity Detection Agent: ranking model

Each agent owns one recommendation signal and exposes a predictable interface for scoring customer context.

## LLM Layer

Option 1: Groq plus LLaMA or Mixtral. This is fast and available within a free tier.

Option 2: Hugging Face plus open models. This is entirely open source and can run locally.

Potential models:

- Gemma 4
- LLaMA 3 8B
- Mixtral 8x7B
- Phi-3 lightweight

RAG can be added to ground explanations in retrieved policy, product, and customer evidence.

Example prompt:

> Customer earns INR 8L/year, spends heavily on travel, has no credit card. Model predicts 78% probability of credit card uptake. Explain WHY and suggest how RM should pitch.

## Data Stack

The first-choice database is PostgreSQL. The second-choice optional database is MongoDB.

## Frontend

The primary frontend target is React plus Tailwind. Streamlit is included as a fallback for extremely simple demos.

## Hosting

- Backend plus ML: Render free tier, Railway, Supabase
- Model: Groq, Hugging Face Spaces, local runtime
- Frontend: Vercel

## Tentative System Flow

Raw Banking Data (Postgres) -> Feature Engineering -> ML Models (CatBoost etc.) -> Prediction Scores -> Ranking Engine -> LLM Explanation Layer -> RM Dashboard

## Potential Features To Add

- Multi-Armed Bandits: real-time learning and adaptive recommendations
- Feedback Loop: RM feedback improves model quality
- Explainability: SHAP values plus LLM explanation
- Conversational Layer: questions such as "Why recommend loan to this customer?"

## Testing Datasets

- https://www.kaggle.com/datasets/abutalhadmaniyar/bank-statements-dataset
- https://www.kaggle.com/datasets/valakhorasani/bank-transaction-dataset-for-fraud-detection

