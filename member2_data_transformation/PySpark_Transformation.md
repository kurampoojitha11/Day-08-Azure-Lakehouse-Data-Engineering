# PySpark Transformation Pipeline

All reusable PySpark helpers live in `code_examples/data_cleaning.py`:
- `standardise_column_names(df)` — lowercase snake_case column headers.
- `trim_string_columns(df)` — strips whitespace on every string column.
- `deduplicate_by_latest(df, key_cols, order_col)` — `Window.partitionBy` + `row_number()` keeping the newest event.
- `validate_billing_amounts(df)` — validates `gross_amount > 0`, `0 <= discount_amount <= gross_amount`, and `abs(net_amount - (gross - discount)) <= 0.01`.

See notebooks `01_bronze_ingestion.ipynb`, `02_silver_cleaning_validation.ipynb`, and `03_gold_aggregations_and_merge.ipynb`.
