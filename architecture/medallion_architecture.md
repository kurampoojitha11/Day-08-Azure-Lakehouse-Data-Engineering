# Medallion Architecture

- **Bronze:** Immutable raw ingestion with audit columns (`_ingest_timestamp`, `_source_file`, `_batch_id`).
- **Silver:** Cleaned, typed, deduplicated entities + data quality flags + billing/payment reconciliation.
- **Gold:** Aggregated analytical marts (`clinic_revenue_kpi`) optimised for BI & SQL queries.
