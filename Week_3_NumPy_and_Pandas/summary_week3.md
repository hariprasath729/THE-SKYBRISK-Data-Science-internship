# Week 3 Summary: NumPy and Pandas for Data Manipulation

## Concepts Learned
- **NumPy Arrays & Operations**: Vectorized arithmetic, array slicing, reshaping, aggregations (`mean`, `std`, `sum`), and **broadcasting** across dimensions.
- **Pandas Series & DataFrames**: Creating tabular data structures, inspecting schemas (`info()`, `describe()`, `head()`), and selecting/filtering via `.loc[]`, `.iloc[]`, and boolean masks.
- **Data Cleaning & Grouping**: Handling missing values (`isna()`, `fillna()`, `dropna()`), removing duplicates (`drop_duplicates()`), and aggregating with `groupby().agg()`.

## Practical Implementations
- **Hands-On Programs**:
  - NumPy matrix/vector operations, broadcasting normalization, and Pandas DataFrame filtering/indexing exercises.
- **Client Project** ([client_project_data_aggregation.py](client_project_data_aggregation.py)):
  - Cleaned a sales dataset by removing duplicate orders and imputing missing `units_sold` and `unit_price` values with category medians, then computed total/average revenue and unit metrics grouped by category.

