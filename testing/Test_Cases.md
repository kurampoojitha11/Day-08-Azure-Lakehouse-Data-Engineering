# Test Cases

1. **TC-01 Schema Check:** Verify all 6 CSVs & 1 JSON parse cleanly into Bronze Delta tables.
2. **TC-02 Deduplication:** Confirm 0 duplicate primary keys in Silver tables.
3. **TC-03 Financial Rule:** Verify `net_amount = gross_amount - discount_amount` within 0.01 tolerance.
4. **TC-04 CDC Idempotency:** Re-running `03_gold_aggregations_and_merge.ipynb` produces identical row counts.
5. **TC-05 Anomaly Flagging:** Verify future timestamps, inactive clinics, and VOID bill payments are flagged rather than silently dropped.
