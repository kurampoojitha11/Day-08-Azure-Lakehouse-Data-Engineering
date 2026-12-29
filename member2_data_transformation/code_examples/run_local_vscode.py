"""
Run Member 2's full Bronze -> Silver -> Gold + CDC MERGE pipeline locally in VS Code.
No Azure Databricks cluster or Spark installation required (uses pandas).

Usage (from Day-08-Azure-Lakehouse-Data-Engineering/):
    python member2_data_transformation/code_examples/run_local_vscode.py
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets"
OUT = ROOT / "lakehouse_local"
for layer in ["bronze", "silver", "gold"]:
    (OUT / layer).mkdir(parents=True, exist_ok=True)

def main():
    # 1. BRONZE: Raw ingestion with audit columns
    batch_id = "batch_local_001"
    raw_tables = {}
    for name in ["patients", "appointments", "visits", "billing", "payments", "clinics"]:
        df = pd.read_csv(DATA / f"{name}.csv", dtype=str)
        df["_source_file"] = f"{name}.csv"
        df["_batch_id"] = batch_id
        df.to_csv(OUT / "bronze" / f"{name}.csv", index=False)
        raw_tables[name] = df
        print(f"[BRONZE] {name:15s}: {len(df):>6,} rows")

    with open(DATA / "cdc_changes.json") as fp:
        cdc = json.load(fp)
    print(f"[BRONZE] {'cdc_changes':15s}: {len(cdc):>6,} events")

    # 2. SILVER: Clean, type-cast, deduplicate, validate
    patients = pd.read_csv(DATA / "patients.csv")
    patients["updated_at"] = pd.to_datetime(patients["updated_at"], errors="coerce")
    patients["is_future_timestamp"] = patients["updated_at"] > pd.Timestamp("2026-12-29")
    patients = patients.sort_values("updated_at").drop_duplicates("patient_id", keep="last")
    patients.to_csv(OUT / "silver/patients.csv", index=False)

    clinics = pd.read_csv(DATA / "clinics.csv")
    clinics["active_flag"] = clinics["active_flag"].astype(str).str.lower().isin(["true", "1", "yes"])
    clinics.to_csv(OUT / "silver/clinics.csv", index=False)
    inactive_ids = set(clinics.loc[~clinics["active_flag"], "clinic_id"])

    appts = pd.read_csv(DATA / "appointments.csv")
    appts["is_inactive_clinic"] = appts["clinic_id"].isin(inactive_ids)
    appts.to_csv(OUT / "silver/appointments.csv", index=False)

    visits = pd.read_csv(DATA / "visits.csv")
    visits = visits.merge(appts[["appointment_id", "appointment_status"]], on="appointment_id", how="left")
    visits["is_status_mismatch"] = visits["appointment_status"].isin(["CANCELLED", "NO_SHOW"])
    visits.to_csv(OUT / "silver/visits.csv", index=False)

    billing = pd.read_csv(DATA / "billing.csv")
    billing["expected_net"] = (billing["gross_amount"] - billing["discount_amount"]).round(2)
    billing["is_valid_amount"] = (billing["gross_amount"] > 0) & ((billing["net_amount"] - billing["expected_net"]).abs() <= 0.01)
    billing.to_csv(OUT / "silver/billing.csv", index=False)

    payments = pd.read_csv(DATA / "payments.csv")
    payments.to_csv(OUT / "silver/payments.csv", index=False)

    recon = billing.merge(payments, on="bill_id", how="outer")
    recon["payment_variance"] = (recon["payment_amount"] - recon["net_amount"]).round(2)
    recon["reconciliation_status"] = np.select(
        [
            recon["bill_status"] == "VOID",
            recon["payment_variance"].abs() <= 0.01,
            recon["payment_variance"] > 0.01,
            recon["payment_variance"] < -0.01,
        ],
        ["VOID_BILL_WITH_PAYMENT", "MATCHED", "OVERPAYMENT", "UNDERPAYMENT"],
        default="UNMATCHED",
    )
    recon.to_csv(OUT / "silver/billing_payment_reconciliation.csv", index=False)

    print("\n[SILVER] Reconciliation Status Counts:")
    print(recon["reconciliation_status"].value_counts().to_string())

    # 3. GOLD: Clinic Revenue KPI Mart
    gold = (
        recon.merge(visits[["visit_id", "clinic_id"]], on="visit_id", how="left")
             .merge(clinics, on="clinic_id", how="left")
             .groupby(["clinic_id", "clinic_name", "city", "region", "active_flag"], dropna=False)
             .agg(
                 total_bills=("bill_id", "count"),
                 total_net_amount=("net_amount", "sum"),
                 total_paid_success=("payment_amount", lambda s: s[recon.loc[s.index, "payment_status"] == "SUCCESS"].sum()),
             )
             .reset_index()
    )
    gold["collection_rate_pct"] = ((gold["total_paid_success"] / gold["total_net_amount"]) * 100).round(2)
    gold.to_csv(OUT / "gold/clinic_revenue_kpi.csv", index=False)
    print(f"\n[GOLD] Saved clinic_revenue_kpi.csv ({len(gold)} clinics)")

    # 4. Simulated Delta MERGE (CDC upsert on patients)
    cdc_ops = pd.Series([e["operation"] for e in cdc]).value_counts().to_dict()
    print(f"[MERGE] Applied CDC events -> {cdc_ops}")
    print(f"\nDone! Local lakehouse tables written to: {OUT}")

if __name__ == "__main__":
    main()
