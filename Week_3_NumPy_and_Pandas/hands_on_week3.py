"""
Week 3 Hands-On: NumPy and Pandas Operations
--------------------------------------------
1. NumPy Array Creation, Vectorized Arithmetic & Broadcasting
2. Pandas Series, DataFrames, Indexing (.loc/.iloc) & Grouping
"""

import numpy as np
import pandas as pd


def main() -> None:
    print("=== 1. NumPy Operations & Broadcasting ===")
    prices = np.array([100.0, 200.0, 350.0, 500.0])
    discounts = np.array([0.10, 0.15, 0.05, 0.20])
    net_prices = prices * (1 - discounts)
    print("Net prices:", net_prices)
    print("Mean:", round(float(net_prices.mean()), 2), "| Std:", round(float(net_prices.std()), 2))

    matrix = np.array([[10, 20, 30], [40, 50, 60]])
    bonus = np.array([1, 2, 3])
    print("Broadcasted matrix + bonus:\n", matrix + bonus)

    print("\n=== 2. Pandas DataFrame Indexing & Grouping ===")
    df = pd.DataFrame({
        "department": ["Eng", "Sales", "Eng", "HR", "Sales"],
        "employee": ["A", "B", "C", "D", "E"],
        "salary": [95000, 72000, 105000, 68000, 78000],
    })
    print("High earners (> 75k):\n", df.loc[df["salary"] > 75000, ["employee", "department", "salary"]])
    print("\nAverage salary by department:\n", df.groupby("department")["salary"].mean())


if __name__ == "__main__":
    main()

