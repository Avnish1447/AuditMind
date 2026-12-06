# Synthetic Data Spec

No public dataset has bank-product uptake labels, so training data is generated. The generator is deterministic (`--seed`) and plants **known** rules so we can verify models recover them.

Location: `ml/data_gen/` (CLI: `python -m ml.data_gen --customers 5000 --seed 42 --out data/processed`). Outputs are CSV and git-ignored.

## Files

`customers.csv`

| Column | Type | Notes |
| --- | --- | --- |
| customer_id | str | `CUST-0001`... |
| age | int | 21-70, roughly normal around 38 |
| annual_income | float | INR, log-normal, median about 6L |
| monthly_debt | float | existing EMIs, 0-60% of monthly income |
| avg_monthly_balance | float | correlated with income |
| tenure_months | int | 1-240 |
| employment_type | str | `salaried`, `self_employed`, `student`, `retired` |
| has_credit_card, has_term_deposit, has_personal_loan | 0/1 | current holdings |

`transactions.csv`: `txn_id, customer_id, date, amount, category, type`. 12 months per customer. Categories: `travel, dining, groceries, utilities, rent, fuel, shopping, health, entertainment, emi, salary`. `type` is `debit` or `credit` (salary is a credit).

`customer_features.csv`: one row per customer with `customer_id` plus exactly the fields of `ml.service.schemas.CustomerFeatures` (`existing_products` joined with `|`). The Spring backend seeds Postgres from this file and `customers.csv`.

`labels.csv`: `customer_id, product, taken` (0/1). One row per customer-product where the customer is **eligible**.

## Eligibility rules (hard filters)

| Product | Eligible when |
| --- | --- |
| credit_card | age >= 21, income >= 3L, no existing card |
| term_deposit | age >= 18, avg_monthly_balance >= 10,000, no existing deposit |
| personal_loan | 21 <= age <= 60, income >= 3L, monthly_debt / monthly_income < 0.5, no existing loan |

## Planted uptake model

`taken ~ Bernoulli(sigmoid(z))`, with `z` below. Add Gaussian noise (sd 0.5) to `z` so the task is not trivially separable.

| Product | z |
| --- | --- |
| credit_card | -2.0 + 6.0 * travel_share + 3.0 * dining_share + 0.4 * log10(income/3L) - 2.0 * debt_ratio |
| term_deposit | -3.0 + 4.0 * min(avg_monthly_balance / monthly_spend, 6) / 6 + 0.03 * (age - 35) |
| personal_loan | -2.5 + 1.5 * spend_trend + 1.0 * (1 - debt_ratio) + 0.8 * (employment_type == salaried) |

`travel_share`, `dining_share`: share of debit spend. `spend_trend`: slope of monthly spend over the 12 months, divided by mean monthly spend. `debt_ratio`: monthly_debt / monthly_income.

These coefficients are the contract between the generator, the feature pipeline and model tests. Change them only in this file and the generator together.

## Acceptance checks for the generator

- Same seed -> byte-identical CSVs.
- Uptake rate per product between 5% and 35%.
- No label rows for ineligible customer-product pairs.
- Logistic Regression on the true features reaches ROC-AUC > 0.75 (otherwise the signal is too noisy).
