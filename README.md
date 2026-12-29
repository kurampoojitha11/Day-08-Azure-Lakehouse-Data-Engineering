# Day 08 — Azure Lakehouse Data Engineering

End-to-end Healthcare Data Lakehouse project (CareBridge Clinics) implementing Medallion Architecture (**Bronze -> Silver -> Gold**), CDC & SCD Type 2, Data Quality Checks, Reconciliation, and SQL Analytics.

## Repository Structure
- `architecture/` — Azure architecture, data flow, medallion design & diagram
- `datasets/` — 6 synthetic CSVs + `cdc_changes.json` (450 events)
- `member1_data_ingestion/` — ADLS Gen2 & ADF pipeline docs + sample JSON
- `member2_data_transformation/` — **Complete Databricks / PySpark / Delta Lake notebooks, scripts, local VS Code runner & screenshots**
- `member3_cdc_scd_data_quality/` — CDC, SCD Type 2, late-arriving data & DQ checks
- `member4_sql_analytics_governance/` — Azure SQL analytics queries, security, monitoring & governance
- `output/` — Generated sample outputs (`sample_transformed_data.csv`, `sample_analytics_results.csv`, `reconciliation_results.csv`)
- `testing/` — Test cases, failure scenarios & testing results
- `report/` — Final project report & team contributions
