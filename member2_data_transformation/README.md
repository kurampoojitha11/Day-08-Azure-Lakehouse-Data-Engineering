# Member 2 — Data Cleaning & Transformation

**Tools:** Azure Databricks, PySpark, Delta Lake (plus instant local VS Code runner in Python/pandas)

## Quick Start in VS Code

### Option A: Instant Run (No Spark / Cluster Needed)
```bash
pip install -r member2_data_transformation/code_examples/requirements.txt
python member2_data_transformation/code_examples/run_local_vscode.py
```
Outputs Bronze, Silver, and Gold tables to `lakehouse_local/` right inside your VS Code workspace.

### Option B: Run PySpark + Delta Lake Notebooks in VS Code or Azure Databricks
1. Open `code_examples/01_bronze_ingestion.ipynb`
2. Open `code_examples/02_silver_cleaning_validation.ipynb`
3. Open `code_examples/03_gold_aggregations_and_merge.ipynb`
4. In Azure Databricks, set `RAW_PATH` to your ADLS Gen2 `abfss://` raw container path.

## Verified Execution Highlights
- **Bronze rows ingested:** 5,000 patients, 15,000 appointments, 10,000 visits, 6,000 billing, 6,000 payments, 20 clinics, 450 CDC events.
- **Data quality flags captured:** 961 future patient `updated_at` timestamps (>2026-12-29), 1,485 appointments at inactive clinics (`CL010`, `CL020`), 1,939 visits tied to `CANCELLED`/`NO_SHOW` appointments.
- **Reconciliation results:** 1,980 exact matches, 673 overpayments, 1,382 underpayments, 1,965 payments tied to `VOID` bills.

## Screenshots
- `screenshots/01_bronze_ingestion_summary.png`
- `screenshots/02_silver_data_quality_checks.png`
- `screenshots/03_gold_kpi_and_merge_results.png`
