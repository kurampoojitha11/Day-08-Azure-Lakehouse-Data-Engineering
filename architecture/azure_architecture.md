# Azure Architecture

Source CSV/JSON files -> Azure Data Factory (ADF) -> ADLS Gen2 (`raw/` landing zone) -> Azure Databricks (PySpark + Delta Lake: `bronze/`, `silver/`, `gold/`) -> Azure SQL Analytics / Power BI -> Azure Monitor & Unity Catalog governance.

See `diagrams/medallion_architecture.png` for the visual flow.
