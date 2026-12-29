# DAY 08 – AZURE LAKEHOUSE DATA ENGINEERING
## Complete Project Report

**Project Name:** CareBridge – Enterprise Healthcare Lakehouse Data Engineering Platform

**Domain:** Healthcare

**Technologies:** Microsoft Azure, Azure Data Factory, ADLS Gen2, Azure Databricks, PySpark, Delta Lake, Azure SQL Database

**Team Size:** 4 Members

**Project Type:** Data Engineering – Lakehouse Architecture

---

# 1. ABSTRACT

The CareBridge Healthcare Lakehouse project aims to develop an enterprise-level data engineering platform using Microsoft Azure services.

The project integrates healthcare-related datasets from multiple sources, processes and transforms the data, maintains historical records, performs data quality checks and generates analytical reports.

The solution follows the Medallion Architecture, consisting of Bronze, Silver and Gold layers.

The project uses Azure Data Factory for data ingestion, Azure Data Lake Storage Gen2 for data storage, Azure Databricks and PySpark for data processing, Delta Lake for reliable data management and Azure SQL Database for analytical reporting.

The platform also implements Change Data Capture (CDC), Slowly Changing Dimension Type 2 (SCD Type 2), data reconciliation, security and monitoring.

# 2. PROJECT OBJECTIVES

The main objectives are:

1. Build a scalable healthcare data lakehouse.
2. Integrate multiple healthcare datasets.
3. Implement full and incremental data ingestion.
4. Develop Bronze, Silver and Gold data layers.
5. Perform data cleaning and transformation.
6. Implement CDC operations.
7. Maintain historical records using SCD Type 2.
8. Implement data quality and reconciliation.
9. Generate business insights using SQL queries.
10. Implement security, privacy and monitoring.

# 3. PROJECT REQUIREMENTS

## 3.1 Functional Requirements

- Ingest healthcare datasets.
- Process incremental records.
- Remove duplicate records.
- Handle missing and invalid values.
- Maintain historical changes.
- Process INSERT, UPDATE and DELETE operations.
- Generate analytical reports.
- Validate source and target records.

## 3.2 Non-Functional Requirements

- Data reliability.
- Scalability.
- Data security.
- Performance.
- Maintainability.
- Data consistency.
- Monitoring and error handling.

# 4. DATASETS USED

The project uses synthetic healthcare datasets.

| Dataset | Description |
|---|---|
| patients.csv | Patient information |
| appointments.csv | Appointment details |
| visits.csv | Patient visit information |
| billing.csv | Billing transactions |
| payments.csv | Payment transactions |
| clinics.csv | Clinic information |
| cdc_changes.json | CDC events |

All records are fictional and are used for development and testing.

# 5. TECHNOLOGY STACK

| Technology | Purpose |
|---|---|
| Azure Portal | Cloud resource management |
| Azure Data Factory | Data ingestion |
| ADLS Gen2 | Data storage |
| Azure Databricks | Data processing |
| PySpark | Data transformation |
| Delta Lake | Reliable lakehouse tables |
| Azure SQL Database | Analytical serving |
| Azure Monitor | Monitoring |
| Log Analytics | Log analysis |
| GitHub | Code collaboration |

# 6. SYSTEM ARCHITECTURE

The project follows the Medallion Architecture.

## 6.1 Data Flow

Source Datasets
↓
Azure Data Factory
↓
Azure Data Lake Storage Gen2
↓
Bronze Layer
↓
Silver Layer
↓
Gold Layer
↓
Azure SQL Database
↓
Business Analytics and Reporting

## 6.2 Bronze Layer

The Bronze layer stores raw data received from source systems.

Activities:
- Store original source records.
- Maintain ingestion timestamps.
- Track batch IDs.
- Preserve source information.
- Support incremental ingestion.

## 6.3 Silver Layer

The Silver layer contains cleaned and validated data.

Activities:
- Remove duplicates.
- Handle missing values.
- Standardise column names.
- Convert data types.
- Validate records.
- Handle invalid data.

## 6.4 Gold Layer

The Gold layer contains business-ready datasets.

Activities:
- Create analytical tables.
- Aggregate healthcare information.
- Calculate clinic performance.
- Prepare billing and payment reports.
- Support business intelligence.

# 7. MISSION-WISE IMPLEMENTATION

## MISSION A – ADLS GEN2 LAKEHOUSE FOUNDATION

Objective:

Create the Azure Data Lake Storage Gen2 foundation for storing healthcare datasets.

Implementation activities:

1. Create an Azure storage account.
2. Enable hierarchical namespace.
3. Create the required containers.
4. Create Landing, Raw, Bronze, Silver and Gold folders.
5. Upload source datasets.
6. Organise files based on dataset and processing layer.
7. Configure access permissions.

Expected output:

- ADLS Gen2 storage account.
- Container and folder structure.
- Uploaded source datasets.
- Storage access configuration.

## MISSION B – ADF METADATA-DRIVEN INGESTION

Objective:

Develop automated data ingestion pipelines using Azure Data Factory.

Implementation activities:

1. Create Azure Data Factory.
2. Configure linked services.
3. Create datasets for CSV and JSON files.
4. Develop ingestion pipelines.
5. Configure pipeline parameters.
6. Implement full data loading.
7. Implement incremental data loading.
8. Maintain ingestion metadata.
9. Capture pipeline execution logs.

Expected output:

- ADF pipelines.
- Linked services.
- Dataset configurations.
- Incremental ingestion results.
- Pipeline execution evidence.

## MISSION C – DATABRICKS, PYSPARK AND DELTA LAKE

Objective:

Clean, transform and process healthcare datasets.

Implementation activities:

1. Create an Azure Databricks workspace.
2. Configure the compute environment.
3. Read source datasets using PySpark.
4. Perform data cleaning.
5. Handle duplicate records.
6. Handle missing values.
7. Standardise data types.
8. Create Bronze Delta tables.
9. Create Silver Delta tables.
10. Create Gold Delta tables.
11. Implement Delta Lake MERGE operations.

Expected output:

- Databricks notebooks.
- Cleaned datasets.
- Delta tables.
- Transformation results.

## MISSION D – CDC AND SCD TYPE 2

Objective:

Implement change tracking and maintain historical data.

### Change Data Capture (CDC)

CDC identifies changes made to source records.

The project handles three operations:

- INSERT – Add new records.
- UPDATE – Modify existing records.
- DELETE – Process deleted records.

Implementation activities:

1. Read CDC JSON files.
2. Identify operation types.
3. Identify business keys.
4. Process insert operations.
5. Process update operations.
6. Process delete operations.
7. Prevent duplicate event processing.
8. Maintain CDC processing status.

### Slowly Changing Dimension Type 2

SCD Type 2 maintains historical versions of records.

The implementation maintains:

- effective_from
- effective_to
- current_flag

When a record changes:

1. Identify the existing record.
2. Expire the previous version.
3. Insert the new version.
4. Maintain historical information.
5. Mark the latest version as current.

Expected output:

- CDC processing results.
- Historical dimension tables.
- SCD Type 2 implementation.
- Historical record tracking.

## MISSION E – DATA QUALITY AND RECONCILIATION

Objective:

Ensure the accuracy and consistency of healthcare data.

Implementation activities:

1. Validate mandatory fields.
2. Check duplicate records.
3. Validate primary and foreign keys.
4. Identify invalid dates.
5. Validate financial amounts.
6. Identify missing values.
7. Handle late-arriving billing corrections.
8. Compare source and target record counts.
9. Generate reconciliation reports.
10. Implement at least five failure-injection scenarios.

Expected output:

- Data quality reports.
- Validation results.
- Reconciliation reports.
- Failure-testing evidence.

## MISSION F – AZURE SQL SERVING AND ANALYTICS

Objective:

Provide business-ready data for analytical reporting.

Implementation activities:

1. Create Azure SQL Database.
2. Create analytical tables.
3. Load curated datasets.
4. Create SQL views.
5. Develop analytical SQL queries.
6. Calculate clinic performance.
7. Analyse appointment trends.
8. Calculate gross revenue, discounts and net revenue.
9. Perform billing and payment reconciliation.

Expected analytical queries:

1. Total number of patients.
2. Total appointments by clinic.
3. Monthly appointment trends.
4. Clinic-wise revenue.
5. Payment status analysis.
6. Billing and payment reconciliation.

Expected output:

- SQL tables.
- SQL views.
- Analytical queries.
- Business reports.

## MISSION G – SECURITY, PRIVACY AND GOVERNANCE

Objective:

Protect healthcare data and establish proper governance.

Implementation activities:

1. Configure Microsoft Entra ID.
2. Implement role-based access control.
3. Restrict access to sensitive information.
4. Apply appropriate permissions.
5. Protect patient-related information.
6. Monitor pipeline execution.
7. Configure logging.
8. Document data access and governance policies.

Expected output:

- Security configuration.
- Access-control documentation.
- Monitoring evidence.
- Governance documentation.

# 8. TEAM MEMBER RESPONSIBILITIES

## MEMBER 1 – AZURE DATA INGESTION

Tools:
Azure Data Factory, ADLS Gen2, Python.

Responsibilities:

- Generate synthetic datasets.
- Create storage containers.
- Upload source files.
- Develop ingestion pipelines.
- Configure linked services.
- Implement full and incremental loads.
- Maintain ingestion logs.

Deliverables:
- Datasets.
- ADF pipelines.
- ADLS folder structure.
- Execution screenshots.

## MEMBER 2 – DATA TRANSFORMATION

Tools:
Azure Databricks, PySpark, Delta Lake.

Responsibilities:

- Read source datasets.
- Clean and standardise data.
- Remove duplicate records.
- Handle missing values.
- Create Bronze, Silver and Gold layers.
- Implement Delta Lake MERGE.

Deliverables:
- PySpark notebooks.
- Transformation scripts.
- Delta tables.
- Execution screenshots.

## MEMBER 3 – CDC, SCD TYPE 2 AND DATA QUALITY

Tools:
Azure Databricks, PySpark, Delta Lake.

Responsibilities:

- Process CDC JSON files.
- Implement INSERT, UPDATE and DELETE operations.
- Implement SCD Type 2.
- Maintain historical records.
- Handle late-arriving billing corrections.
- Prevent duplicate CDC processing.
- Perform data quality validation.
- Test failure scenarios.
- Perform source-to-target reconciliation.

Deliverables:
- CDC implementation.
- SCD Type 2 tables.
- Historical tracking results.
- Data quality reports.
- Failure-testing evidence.

## MEMBER 4 – SQL ANALYTICS, SECURITY AND MONITORING

Tools:
Azure SQL Database, SQL, Azure Monitor.

Responsibilities:

- Create analytical tables.
- Write SQL queries.
- Generate clinic performance reports.
- Analyse billing and payments.
- Configure security documentation.
- Monitor pipeline execution.
- Prepare architecture diagrams.
- Prepare final project presentation.

Deliverables:
- SQL scripts.
- Analytical reports.
- Security documentation.
- Monitoring evidence.
- Final presentation.

# 9. DATA QUALITY TESTING

The project includes the following validation scenarios:

1. Duplicate record detection.
2. Missing mandatory fields.
3. Invalid date formats.
4. Invalid financial amounts.
5. Duplicate CDC event processing.
6. Late-arriving billing corrections.
7. Invalid foreign-key references.

The results are recorded for validation and reconciliation.

# 10. FAILURE INJECTION AND RECOVERY

The project tests failure scenarios to verify reliability.

Examples:

1. Duplicate source records.
2. Invalid input data.
3. Missing required columns.
4. Duplicate CDC events.
5. Processing interruption.

For each scenario, the team records the error, expected behaviour, recovery method and actual execution result.

# 11. EXPECTED PROJECT OUTCOMES

The completed platform is expected to provide:

- Automated healthcare data ingestion.
- Reliable data storage.
- Structured Bronze, Silver and Gold layers.
- Incremental processing.
- CDC implementation.
- SCD Type 2 historical tracking.
- Data quality validation.
- Source-to-target reconciliation.
- Analytical SQL reports.
- Security and monitoring documentation.

# 12. CHALLENGES AND SOLUTIONS

| Challenge | Proposed Solution |
|---|---|
| Duplicate records | Deduplication |
| Missing values | Data validation |
| Changing source records | CDC |
| Historical tracking | SCD Type 2 |
| Late billing corrections | Incremental reprocessing |
| Pipeline failures | Logging and recovery |
| Data inconsistency | Reconciliation |
| Unauthorised access | RBAC |

# 13. CONCLUSION

The CareBridge Enterprise Healthcare Lakehouse project demonstrates how modern data engineering technologies can be used to build a reliable and scalable healthcare data platform.

By integrating Azure Data Factory, ADLS Gen2, Azure Databricks, PySpark, Delta Lake and Azure SQL Database, the solution supports data ingestion, transformation, historical tracking and analytical reporting.

The implementation of CDC, SCD Type 2, data quality checks and reconciliation improves data reliability and consistency.

The project also demonstrates the importance of security, monitoring and governance in enterprise data engineering.

Overall, this project provides practical exposure to Azure-based lakehouse architecture and modern data engineering concepts.

# 14. FINAL PROJECT DELIVERABLES

1. Synthetic healthcare datasets.
2. ADLS Gen2 storage structure.
3. Azure Data Factory pipelines.
4. Databricks notebooks.
5. Bronze, Silver and Gold Delta tables.
6. CDC implementation.
7. SCD Type 2 implementation.
8. Data quality reports.
9. Failure-testing evidence.
10. Reconciliation reports.
11. Azure SQL analytical queries.
12. Security and monitoring documentation.
13. Architecture diagram.
14. Final project presentation.

---

**REPORT END**

**Project:** CareBridge – Enterprise Healthcare Lakehouse Data Engineering Platform

**Team:** 4 Members

**Note:** This is the consolidated project report template. Update the implementation sections with actual tool configurations, execution results, screenshots and test evidence after the team completes the work. Do not describe simulated components as deployed Azure services.
