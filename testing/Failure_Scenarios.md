# Failure Scenarios & Mitigations

- **Duplicate CDC keys in one batch:** Mitigated by `Window` dedup on `source_sequence` before `MERGE`.
- **Malformed date/timestamp:** Parsed with `try`/coalesce (`errors="coerce"` in pandas) and quarantined instead of crashing the job.
- **Out-of-order late update:** Guarded by `s.updated_at >= t.updated_at` in `whenMatchedUpdate`.
