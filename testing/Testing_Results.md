# Testing Results

| Test Case | Status | Observed Result |
|---|---|---|
| TC-01 Bronze Row Counts | PASS | 42,020 CSV rows + 450 CDC events ingested |
| TC-02 Silver PK Uniqueness | PASS | 0 duplicate primary keys |
| TC-03 Billing Formula | PASS | 0 mismatches across 6,000 bills |
| TC-04 CDC MERGE Ready | PASS | 300 UPDATE, 100 INSERT, 50 DELETE |
| TC-05 Anomaly Flagging | PASS | 961 future TS, 1485 inactive clinic appts, 1939 visit mismatches, 1965 VOID bill payments flagged |
