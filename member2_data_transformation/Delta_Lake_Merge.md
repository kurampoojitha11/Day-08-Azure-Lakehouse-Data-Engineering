# Delta Lake MERGE (Upsert) Implementation

Notebook `03_gold_aggregations_and_merge.ipynb` implements idempotent `MERGE INTO` on `silver/patients` using `bronze/cdc_changes` (450 events: 300 `UPDATE`, 100 `INSERT`, 50 `DELETE`):

- **Deduplication first:** Uses `Window.partitionBy("business_key").orderBy(desc("source_sequence"))` to guarantee at most one row per key per MERGE batch (avoiding `DELTA_MULTIPLE_SOURCE_ROW_MATCHING_TARGET_ROW_IN_MERGE`).
- **Matched `DELETE`:** Deletes matching target row (or soft-delete flag when used with Member 3 SCD Type 2).
- **Matched `UPDATE`:** Updates only when `s.updated_at >= t.updated_at` (protects against out-of-order late replays).
- **Not Matched `INSERT`:** Inserts brand-new patient keys safely with sensible defaults.
