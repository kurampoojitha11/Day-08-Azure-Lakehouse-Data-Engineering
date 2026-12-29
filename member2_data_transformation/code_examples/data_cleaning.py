"""Reusable PySpark cleaning & validation helpers for Member 2."""
from pyspark.sql import DataFrame, Window
from pyspark.sql import functions as F


def standardise_column_names(df: DataFrame) -> DataFrame:
    """Lowercase, trim, and replace spaces/hyphens with underscores."""
    for c in df.columns:
        clean = c.strip().lower().replace(" ", "_").replace("-", "_")
        if clean != c:
            df = df.withColumnRenamed(c, clean)
    return df


def trim_string_columns(df: DataFrame) -> DataFrame:
    """Trim leading/trailing whitespace on all string columns."""
    for name, dtype in df.dtypes:
        if dtype == "string":
            df = df.withColumn(name, F.trim(F.col(name)))
    return df


def deduplicate_by_latest(df: DataFrame, key_cols: list[str], order_col: str) -> DataFrame:
    """Keep the most recent record per business key."""
    w = Window.partitionBy(*key_cols).orderBy(F.col(order_col).desc_nulls_last())
    return df.withColumn("_rn", F.row_number().over(w)).filter(F.col("_rn") == 1).drop("_rn")


def validate_billing_amounts(df: DataFrame) -> DataFrame:
    """Validate gross > 0, 0 <= discount <= gross, and net == gross - discount."""
    return (
        df.withColumn("expected_net", F.round(F.col("gross_amount") - F.col("discount_amount"), 2))
          .withColumn("is_valid_amount",
              (F.col("gross_amount") > 0) &
              (F.col("discount_amount") >= 0) &
              (F.col("discount_amount") <= F.col("gross_amount")) &
              (F.abs(F.col("net_amount") - F.col("expected_net")) <= 0.01)
          )
    )
