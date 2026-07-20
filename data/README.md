# Data Setup

Raw and processed datasets are intentionally excluded from git. Place downloaded source files in `data/raw/` and generated feature tables in `data/processed/`.

## Kaggle Test Datasets

- [Bank Statements Dataset](https://www.kaggle.com/datasets/abutalhadmaniyar/bank-statements-dataset): sample bank statement data for transaction parsing, spend summaries, and feature engineering experiments.
- [Bank Transaction Dataset for Fraud Detection](https://www.kaggle.com/datasets/valakhorasani/bank-transaction-dataset-for-fraud-detection): transaction-level banking data useful for tabular modeling, categorical handling, and baseline ML workflows.

## Loading Data

1. Download each dataset with the Kaggle CLI or browser.
2. Store original files under `data/raw/`.
3. Use `ml/feature_engineering/build_features.py` to create customer-level feature tables.
4. Write generated outputs to `data/processed/`.

