# Testing Report Summary

- Total raw rows validated: **42,470** (42,020 CSV rows + 450 CDC JSON events).
- Referential integrity checks: **0 orphan foreign keys** across patients, clinics, appointments, visits, billing, and payments.
- Billing formula check (`net_amount = gross_amount - discount_amount`): **0 errors**.
- Flagged business anomalies: **961** future patient timestamps, **1,485** bookings at inactive clinics, **1,939** visits linked to `CANCELLED`/`NO_SHOW` appointments, and **1,965** payments tied to `VOID` bills.
