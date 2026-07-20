import pandas as pd


def build_customer_features(transactions: pd.DataFrame) -> pd.DataFrame:
    """Aggregate raw transactions into customer-level recommendation features."""
    if transactions.empty:
        return pd.DataFrame()

    required = {"customer_id", "amount"}
    missing = required.difference(transactions.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    return transactions.groupby("customer_id", as_index=False).agg(
        total_spend=("amount", "sum"),
        average_transaction=("amount", "mean"),
        transaction_count=("amount", "count"),
    )
