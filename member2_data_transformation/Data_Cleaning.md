# Data Cleaning Strategy

| Table | Issue Checked | Finding in Dataset | Action Taken in Silver |
|---|---|---|---|
| `patients.csv` | Nulls / Duplicates | 0 nulls, 0 dupes | Trim strings, enforce `DATE`/`TIMESTAMP`, dedupe by `patient_id` |
| `patients.csv` | Future timestamps (`updated_at > 2026-12-29`) | **961 rows** | Flagged with `is_future_timestamp = true` (preserved for audit) |
| `clinics.csv` | Inactive clinics | 2 (`CL010`, `CL020`) | Cast `active_flag` to boolean |
| `appointments.csv` | Bookings at inactive clinics | **1,485 rows** | Flagged with `is_inactive_clinic = true` |
| `visits.csv` | Visits linked to `CANCELLED`/`NO_SHOW` | **1,939 rows** | Flagged with `is_status_mismatch = true` |
| `billing.csv` | `net_amount != gross - discount` | 0 formula mismatches | Cast to `DECIMAL(12,2)`, enforce `is_valid_amount` check |
| `payments.csv` | Payments vs `billing.net_amount` | 673 over / 1,382 under / 1,965 on `VOID` | Classified in `reconciliation_status` |
