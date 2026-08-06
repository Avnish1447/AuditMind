# System Flow

```mermaid
flowchart TD
    A["Raw Banking Data (Postgres)"] --> B["Feature Engineering"]
    B --> C["ML Models (CatBoost etc.)"]
    C --> D["Prediction Scores"]
    D --> E["Ranking Engine"]
    E --> F["LLM Explanation Layer"]
    F --> G["RM Dashboard"]
```

