# Data Setup

Raw and processed datasets are excluded from git. Generated files go in `data/processed/`; downloaded files in `data/raw/`.

## Training data: synthetic

Model training uses the seeded generator described in [synthetic_data_spec.md](../docs/READMEs/synthetic_data_spec.md) (`ml/data_gen/`, once implemented).

## Kaggle datasets (realism checks only)

They have no product-uptake labels, so they cannot train the recommender. Use them to check that the transaction feature pipeline handles real-world messiness.

- [Bank Statements Dataset](https://www.kaggle.com/datasets/abutalhadmaniyar/bank-statements-dataset)
- [Bank Transaction Dataset for Fraud Detection](https://www.kaggle.com/datasets/valakhorasani/bank-transaction-dataset-for-fraud-detection)

Download with the Kaggle CLI or browser into `data/raw/`.
