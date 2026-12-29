# Data Flow

1. **Extract & Land (Member 1):** ADF Copy Activity ingests CSV/JSON into ADLS Gen2 `raw/`.
2. **Standardise & Transform (Member 2):** Databricks notebooks build Bronze, Silver, and Gold Delta tables and run `MERGE` upserts.
3. **CDC, SCD2 & Quality (Member 3):** Applies `cdc_changes.json` into SCD Type 2 history tables and handles late-arriving data.
4. **Serve & Govern (Member 4):** Exposes curated Gold views via Azure SQL with RBAC, masking, and monitoring.
