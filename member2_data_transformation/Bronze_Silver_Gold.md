# Bronze, Silver & Gold Delta Tables

1. **Bronze Layer (`lakehouse_delta/bronze/`)**: Raw schema preserved as strings plus `_ingest_timestamp`, `_source_file`, and `_batch_id` audit metadata for replayability.
2. **Silver Layer (`lakehouse_delta/silver/`)**: Typed, trimmed, deduplicated, enriched tables (`patients`, `appointments`, `visits`, `billing`, `payments`, `clinics`, `billing_payment_reconciliation`) with explicit DQ flag columns.
3. **Gold Layer (`lakehouse_delta/gold/`)**: Aggregated `clinic_revenue_kpi` mart joining billing/payments reconciliation with visits and clinics to expose net revenue, successful collections, collection rate %, and exception counts per clinic.
