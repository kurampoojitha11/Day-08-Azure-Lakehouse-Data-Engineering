# Incremental Loading

Watermark table tracks `last_loaded_updated_at` per entity so subsequent pipeline runs fetch only new or modified records.
