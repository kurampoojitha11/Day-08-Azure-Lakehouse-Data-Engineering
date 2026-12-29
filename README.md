# 🏥 CareBridge – Enterprise Healthcare Lakehouse Platform

> An end-to-end Azure Lakehouse Data Engineering project for managing healthcare data, processing changes, maintaining data quality, and generating meaningful analytics.

## 📌 1. Project Overview

**CareBridge** is a healthcare data engineering solution designed to collect, store, transform, validate, and analyze healthcare information using the Azure data ecosystem.

The platform processes patient, appointment, visit, billing, payment, and clinic datasets through a structured Lakehouse architecture.

### 🎯 Project Objectives

- Build a scalable healthcare data pipeline.
- Ingest and organize multiple datasets.
- Clean and transform raw healthcare data.
- Implement Change Data Capture (CDC).
- Maintain historical records using Slowly Changing Dimension Type 2 (SCD2).
- Perform data quality checks and reconciliation.
- Generate analytical insights using SQL.
- Implement security and monitoring practices.

## 🛠️ 2. Technology Stack

| Technology | Purpose |
|---|---|
| Azure Data Factory | Data ingestion and orchestration |
| Azure Data Lake Storage Gen2 | Data storage |
| Azure Databricks | Data processing |
| PySpark | Data transformation |
| Delta Lake | Reliable data storage and updates |
| Azure SQL Database | Analytics and reporting |
| Azure Monitor | Monitoring and alerts |
| Microsoft Entra ID | Identity and access management |
| GitHub | Version control and collaboration |

## 🏗️ 3. Project Architecture

```text
Healthcare Source Datasets
          |
          v
   Azure Data Factory
          |
          v
 Azure Data Lake Storage
       (Raw Layer)
          |
          v
   Azure Databricks
        PySpark
          |
          v
    Bronze Layer
          |
          v
    Silver Layer
          |
          v
     Gold Layer
          |
          v
   Azure SQL Database
          |
          v
  Analytics & Reporting

Supporting Processes:
CDC | SCD2 | Data Quality | Reconciliation
Security | Monitoring
```

## 👥 4. Team Responsibilities

### 👤 Member 1 – Data Ingestion & Azure Storage

**Main responsibility:** Bring healthcare datasets into the Lakehouse.

Tasks:
- Configure Azure Data Lake Storage Gen2.
- Create storage containers and folder structures.
- Upload source datasets into the raw layer.
- Configure Azure Data Factory linked services and datasets.
- Develop ingestion pipelines.
- Support full and incremental data loading.
- Maintain ingestion logs, batch IDs, and timestamps.

**Expected deliverables:**
- Storage configuration
- ADF pipelines
- Raw data files
- Ingestion screenshots and documentation

---

### 👤 Member 2 – Data Cleaning & Transformation

**Main responsibility:** Convert raw data into clean and structured datasets.

Tasks:
- Read source files using PySpark.
- Handle missing and duplicate records.
- Correct data types and timestamps.
- Implement Bronze, Silver, and Gold transformations.
- Store transformed data using Delta Lake.
- Implement Delta MERGE operations where required.
- Perform transformation validation.

**Expected deliverables:**
- PySpark notebooks
- Bronze, Silver, and Gold datasets
- Transformation validation results
- Screenshots and documentation

---

### 👤 Member 3 – CDC, SCD2 & Data Quality

**Main responsibility:** Track data changes, preserve historical records, and validate data accuracy.

Tasks:
- Process CDC events from `cdc_changes.json`.
- Handle INSERT, UPDATE, and DELETE operations.
- Implement Slowly Changing Dimension Type 2.
- Maintain historical versions of records.
- Manage `effective_from`, `effective_to`, and `current_flag`.
- Ensure CDC processing is idempotent.
- Handle late-arriving billing corrections.
- Implement data quality checks.
- Design five failure scenarios and recovery approaches.
- Perform source-to-target reconciliation.

**Expected deliverables:**
- CDC processing notebook
- SCD Type 2 implementation
- Data quality validation notebook
- Failure and recovery documentation
- Reconciliation results

---

### 👤 Member 4 – SQL Analytics, Security & Monitoring

**Main responsibility:** Generate business insights and support secure operations.

Tasks:
- Configure Azure SQL Database.
- Create analytical tables and views.
- Develop six SQL analytical queries.
- Calculate clinic performance metrics.
- Analyze revenue and discounts.
- Reconcile billing and payment information.
- Configure role-based access control.
- Set up monitoring and alerts.
- Prepare architecture documentation and presentation.

**Expected deliverables:**
- SQL scripts
- Analytical views and reports
- Security configuration
- Monitoring screenshots
- Final presentation

## 📂 5. Dataset Information

The project uses the following synthetic healthcare datasets:

| Dataset | Records | Description |
|---|---:|---|
| patients.csv | 5,000 | Patient information |
| appointments.csv | 15,000 | Appointment details |
| visits.csv | 10,000 | Patient visit records |
| billing.csv | 6,000 | Billing information |
| payments.csv | 6,000 | Payment records |
| clinics.csv | 20 | Clinic information |
| cdc_changes.json | 450 | Change Data Capture events |

*All datasets contain fictional information for project development and testing.*

## 📁 6. Repository Structure

```text
Day08_Azure_Lakehouse/
│
├── datasets/
│   ├── patients.csv
│   ├── appointments.csv
│   ├── visits.csv
│   ├── billing.csv
│   ├── payments.csv
│   ├── clinics.csv
│   └── cdc_changes.json
│
├── member1_ingestion/
│   ├── adf_pipelines/
│   └── ingestion_documentation/
│
├── member2_transformation/
│   ├── notebooks/
│   └── transformation_scripts/
│
├── member3_cdc_scd/
│   ├── notebooks/
│   ├── cdc_processing/
│   ├── scd2_implementation/
│   ├── data_quality/
│   └── reconciliation/
│
├── member4_analytics/
│   ├── sql_scripts/
│   ├── reports/
│   └── monitoring/
│
├── architecture/
├── screenshots/
├── reports/
└── README.md
```

## 🔄 7. Data Processing Workflow

1. **Ingestion:** Collect healthcare source datasets.
2. **Storage:** Store raw files in ADLS Gen2.
3. **Transformation:** Clean and process data using PySpark.
4. **Bronze Layer:** Preserve ingested data.
5. **Silver Layer:** Store cleaned and validated data.
6. **Gold Layer:** Prepare business-ready datasets.
7. **CDC:** Process inserted, updated, and deleted records.
8. **SCD2:** Preserve historical changes.
9. **Data Quality:** Validate completeness, uniqueness, and consistency.
10. **Analytics:** Generate SQL-based healthcare insights.

## 🤝 8. Team Collaboration

Each member develops their assigned module independently using the common project datasets.

For successful integration:
- Follow agreed dataset and column names.
- Maintain consistent data types and schemas.
- Share notebook outputs and implementation details.
- Document dependencies between modules.
- Test the integrated pipeline before final submission.
- Keep code and documentation updated in GitHub.

## 📦 9. Final Project Deliverables

- Azure Lakehouse architecture
- Data ingestion pipelines
- PySpark transformation notebooks
- Bronze, Silver, and Gold layers
- CDC implementation
- SCD Type 2 implementation
- Data quality checks
- Failure scenarios and recovery approaches
- Source-to-target reconciliation
- SQL analytics and reports
- Security and monitoring configuration
- Screenshots and project documentation
- Final hackathon presentation

## 🏁 10. Expected Outcome

The completed CareBridge platform will demonstrate an end-to-end healthcare data engineering workflow using Azure technologies, with reliable data processing, historical change tracking, data validation, and analytical reporting.

**Project:** Day 08 – Azure Lakehouse Data Engineering Hackathon  
**Team:** 4 Members  
**Domain:** Healthcare  
**Platform:** Microsoft Azure
