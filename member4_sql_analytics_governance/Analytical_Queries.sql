-- CareBridge Healthcare Lakehouse Analytical Queries

-- 1. Net Billing & Collection Rate by Clinic
SELECT
    clinic_id,
    clinic_name,
    city,
    total_bills,
    total_net_amount,
    total_paid_success,
    collection_rate_pct
FROM gold.clinic_revenue_kpi
ORDER BY total_net_amount DESC;

-- 2. Billing vs Payment Reconciliation Breakdown
SELECT
    reconciliation_status,
    COUNT(*) AS pair_count,
    ROUND(SUM(net_amount), 2) AS total_billed,
    ROUND(SUM(payment_amount), 2) AS total_paid
FROM silver.billing_payment_reconciliation
GROUP BY reconciliation_status
ORDER BY pair_count DESC;
