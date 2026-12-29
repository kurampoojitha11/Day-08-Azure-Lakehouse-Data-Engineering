# Late Arriving Data

Handled via watermark lookback windows and timestamp guards (`s.updated_at >= t.updated_at`) during Delta Lake MERGE.
