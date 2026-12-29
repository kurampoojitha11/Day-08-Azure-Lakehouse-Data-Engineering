# TESTING REPORT – ACTUAL DATA VALIDATION RESULTS

## 1. Overall Dataset Validation

The CareBridge Healthcare Lakehouse project was tested using synthetic healthcare datasets containing CSV records and CDC JSON events.

The validation covered record counts, referential integrity, billing calculations and business-rule anomalies.

### 1.1 Dataset Validation Summary

| Validation Metric | Actual Result |
|---|---:|
| Total raw rows validated | 42,470 |
| CSV records | 42,020 |
| CDC JSON events | 450 |
| Orphan foreign keys | 0 |
| Billing formula errors | 0 |

### 1.2 Referential Integrity Validation

Foreign-key relationships were validated across the following datasets:

- Patients
- Clinics
- Appointments
- Visits
- Billing
- Payments

**Result:** Zero orphan foreign keys were identified.

This confirms that all tested foreign-key references matched corresponding parent records.

### 1.3 Billing Formula Validation

The billing calculation was validated using the following business rule:

`net_amount = gross_amount - discount_amount`

**Actual Result:** 0 billing formula errors.

This confirms that all tested billing records satisfied the defined calculation.

## 2. Business Anomaly Detection

The following business anomalies were identified during validation.

| Anomaly | Records Flagged |
|---|---:|
| Future patient timestamps | 961 |
| Bookings at inactive clinics | 1,485 |
| Visits linked to CANCELLED/NO_SHOW appointments | 1,939 |
| Payments tied to VOID bills | 1,965 |
| **Total flagged anomaly instances** | **6,350** |

Note: The same record may potentially appear in more than one anomaly category. Therefore, 6,350 represents flagged anomaly instances, not necessarily unique records.

### 2.1 Future Patient Timestamps

**Finding:** 961 records contained future patient timestamps.

**Validation Rule:** Patient-related timestamps should not exceed the defined validation reference date.

**Recommended Action:** Identify affected records, verify source timestamps and quarantine or correct invalid records according to business rules.

### 2.2 Bookings at Inactive Clinics

**Finding:** 1,485 appointments were associated with inactive clinics.

**Validation Rule:** Appointments should follow the clinic activation rules applicable to the appointment date.

**Recommended Action:** Flag affected appointments and verify clinic status and appointment dates.

### 2.3 Visits Linked to Cancelled or No-Show Appointments

**Finding:** 1,939 visits were linked to appointments with CANCELLED or NO_SHOW status.

**Validation Rule:** Completed visits should have valid appointment relationships and consistent appointment statuses.

**Recommended Action:** Investigate inconsistent appointment and visit records.

### 2.4 Payments Tied to Void Bills

**Finding:** 1,965 payment records were associated with bills having VOID status.

**Validation Rule:** Payments linked to void bills require investigation and appropriate financial reconciliation.

**Recommended Action:** Flag these transactions and verify payment status, refunds and billing corrections.

## 3. Testing Results Interpretation

The validation results demonstrate:

1. Referential integrity was maintained across the tested datasets.
2. Billing calculations were consistent with the defined formula.
3. Business-rule anomalies were detected successfully.
4. The validation process identified records requiring further investigation.
5. Data quality rules can be applied before publishing records into the Gold layer.

## 4. Final Testing Conclusion

The initial dataset validation successfully examined 42,470 raw records and CDC events.

No orphan foreign keys or billing formula errors were identified.

However, 6,350 anomaly instances were flagged across four business-rule checks. These findings require investigation and appropriate handling through data quality rules, quarantine mechanisms and reconciliation processes.

The results demonstrate that the CareBridge Lakehouse validation framework can identify both structural data issues and business-level inconsistencies.

**Testing Status:** Initial dataset validation completed. Anomaly investigation, remediation and post-correction validation remain to be completed.
