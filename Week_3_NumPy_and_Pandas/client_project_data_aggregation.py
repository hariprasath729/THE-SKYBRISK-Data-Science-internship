"""
Week 3 Client Project: Dataset Cleaning and Aggregation with NumPy & Pandas
-------------------------------------------------------------------------
Loads a sample sales dataset (with missing values and duplicates), cleans it,
computes summary statistics, and aggregates revenue & units sold by category
and region.
"""

import numpy as np
import pandas as pd


def create_sample_dataset() -> pd.DataFrame:
    """Create a realistic sample sales DataFrame with missing values and duplicates."""
    data = {
        "order_id": [101, 102, 103, 104, 105, 106, 107, 108, 103],
        "region": ["North", "South", "East", "West", "North", "East", "South", "West", "East"],
        "category": ["Electronics", "Furniture", "Electronics", "Office", "Furniture", "Office", "Electronics", "Furniture", "Electronics"],
        "units_sold": [5, 2, np.nan, 10, 3, 7, np.nan, 4, np.nan],
        "unit_price": [250.0, 400.0, 180.0, 25.0, 420.0, np.nan, 310.0, 380.0, 180.0],
    }
    return pd.DataFrame(data)


def clean_and_aggregate(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Clean missing values/duplicates and aggregate metrics by category."""
    cleaned = df.drop_duplicates(subset=["order_id"]).copy()

    # Fill missing numeric values with category median (fallback to overall median)
    for col in ["units_sold", "unit_price"]:
        cleaned[col] = cleaned.groupby("category")[col].transform(
            lambda s: s.fillna(s.median())
        )
        cleaned[col] = cleaned[col].fillna(cleaned[col].median())

    cleaned["revenue"] = cleaned["units_sold"] * cleaned["unit_price"]

    summary = (
        cleaned.groupby("category", as_index=False)
        .agg(
            orders=("order_id", "count"),
            total_units=("units_sold", "sum"),
            avg_unit_price=("unit_price", "mean"),
            total_revenue=("revenue", "sum"),
            avg_revenue=("revenue", "mean"),
        )
        .round(2)
        .sort_values(by="total_revenue", ascending=False)
    )
    return cleaned, summary


def main() -> None:
    raw_df = create_sample_dataset()
    print("=== Raw Dataset ===")
    print(raw_df, "\n")

    cleaned_df, summary_df = clean_and_aggregate(raw_df)
    print("=== Cleaned Dataset ===")
    print(cleaned_df, "\n")

    print("=== Aggregated Summary by Category ===")
    print(summary_df.to_string(index=False))


if __name__ == "__main__":
    main()

