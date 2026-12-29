# CareBridge – Day 08 Testing Report

**Project:** CareBridge – Enterprise Lakehouse, Incremental Integration & Historical Analytics Challenge  
**Testing Date:** 29 December 2026  
**Environment:** Microsoft Azure  
**Storage:** Azure Data Lake Storage Gen2  
**Orchestration:** Azure Data Factory  
**Processing:** Azure Databricks, PySpark and Delta Lake

---

## 1. Testing Objective

The objective of testing was to verify the Azure storage setup, data ingestion pipelines, data transformation, analytical outputs and CDC processing implemented for the CareBridge project.

Only the synthetic healthcare datasets supplied for the hackathon were used. No real patient information was used.

## 2. Test Environment and Source Data

The project used the Azure Resource Group `rg-carebridge-day08` and ADLS Gen2 Storage Account `stcarebridged08tm`, with hierarchical namespace enabled.

The following storage containers were created:

- landing
- raw
- bronze
- silver
- gold
- quarantine
- cdc
- logs

The supplied datasets were:

| Dataset | Format | Expected Records |
|---|---|---:|
| Patients | CSV | 5,000 |
| Appointments | CSV | 15,000 |
| Visits | CSV | 10,000 |
| Billing | CSV | 6,000 |
| Payments | CSV | 6,000 |
| Clinics | CSV | 20 |
| CDC Changes | JSON | 450 |

## 3. Test Cases and Results

| Test ID | Test Scenario | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| TC-01 | Create ADLS Gen2 Storage Account | Storage account created successfully | Storage account created with hierarchical namespace enabled | PASS |
| TC-02 | Create Storage Containers | All required containers available | Eight project containers created successfully | PASS |
| TC-03 | Upload Source Datasets | All datasets uploaded to storage | Six CSV files uploaded to Landing and CDC JSON uploaded to CDC | PASS |
| TC-04 | Configure Linked Service | Data Factory connects to ADLS Gen2 | Managed Identity configured and connection test successful | PASS |
| TC-05 | Configure Datasets | Source and destination datasets configured | Seven source and seven destination datasets created | PASS |
| TC-06 | Patients Pipeline | Patients data copied to Raw | Pipeline executed successfully and output verified | PASS |
| TC-07 | Appointments Pipeline | Appointments data copied to Raw | Pipeline executed successfully and output verified | PASS |
| TC-08 | Remaining Pipelines | Remaining datasets copied to Raw | Visits, Billing, Payments, Clinics and CDC pipelines executed successfully | PASS |
| TC-09 | Payments Validation | Correct payment records available in Raw | Source mapping corrected and 6,000 payment records verified | PASS |
| TC-10 | Raw Storage Access | Databricks can access configured storage | Raw storage location successfully listed during connection validation | PASS |
| TC-11 | Bronze Ingestion | Raw datasets converted into Delta format | Six CSV datasets ingested into Bronze with metadata | PASS |
| TC-12 | Silver Transformation | Data cleaned and validated | Six Silver datasets processed and schemas/counts validated | PASS |
| TC-13 | Gold Analytics | Analytical datasets generated | Clinic Performance: 20, Monthly Revenue: 13, Payment Reconciliation: 6,000 records | PASS |
| TC-14 | CDC Event Processing | INSERT, UPDATE and DELETE events identified | 100 INSERT, 300 UPDATE and 50 DELETE events identified | PASS |
| TC-15 | Patient SCD Type 2 | Historical patient records maintained | 5,450 history records, 5,050 current active records and 50 deleted records reported | PASS |
| TC-16 | CDC Deduplication | Duplicate CDC events removed | 450 deduplicated events reported | PASS |
| TC-17 | Clinic CDC Validation | Clinic history changes available | No clinic events were present in the supplied CDC file | NOT APPLICABLE |
| TC-18 | Data Quality and Quarantine | Invalid records identified and quarantined | Final quarantine output was not verified | NOT VERIFIED |
| TC-19 | Late-Arriving Billing Data | Late billing updates identified | Detection logic prepared, but final output not verified | NOT VERIFIED |
| TC-20 | Source-to-Target Reconciliation | Source and target records reconciled | Final end-to-end reconciliation not verified | NOT VERIFIED |

## 4. Layer-wise Validation

### Landing Layer

Verified that the six CSV datasets and CDC JSON file were uploaded to their intended storage locations.

### Raw Layer

Verified successful data ingestion using Azure Data Factory Copy Activity. The Payments pipeline source mapping was corrected, and 6,000 payment records were verified.

### Bronze Layer

The six CSV datasets were ingested into Bronze in Delta format. Ingestion timestamp and source dataset metadata were added.

### Silver Layer

The six datasets were cleaned and validated. Transformations included handling empty values, standardizing selected text fields, removing duplicates, filtering records with missing primary keys and applying appropriate data types.

### Gold Layer

The following analytical outputs were generated and validated:

| Gold Dataset | Record Count |
|---|---:|
| Clinic Performance | 20 |
| Monthly Revenue | 13 |
| Payment Reconciliation | 6,000 |

### CDC and Historical Processing

The supplied CDC file contained 450 patient events, consisting of 100 INSERT, 300 UPDATE and 50 DELETE operations.

The reported patient SCD Type 2 output contained 5,450 historical records, 5,050 current active records and 50 deleted records.

Clinic CDC processing was not applicable because the supplied CDC file contained patient events only.

## 5. Issues Identified and Resolutions

**Storage Permissions:** The Data Factory managed identity required appropriate storage permissions. Storage Blob Data Contributor access was assigned, and the linked service connection test succeeded.

**Incorrect Payments Source:** The Payments pipeline initially referenced the Patients source dataset. The source configuration was corrected to `DS_Payments_Raw`, and the pipeline was executed again. The Raw Payments output was verified with 6,000 records.

**Databricks Authentication:** Some direct ABFSS notebook operations returned an Azure invalid credentials configuration error. The configured Unity Catalog external locations were visible in Catalog Explorer. Direct-path access was therefore not considered fully verified for every notebook operation.

**Clinic CDC Data:** The supplied CDC file contained only patient events. Therefore, clinic historical changes could not be tested using the available input.

## 6. Overall Testing Summary

The core Azure storage configuration, Data Factory ingestion pipelines, Bronze and Silver transformations, Gold analytical outputs and reported patient CDC/SCD Type 2 results were validated.

The final quarantine and recovery output, late-arriving billing output and end-to-end source-to-target reconciliation were not fully verified during this testing cycle. These checks have been clearly identified as pending verification.

## 7. Conclusion

The CareBridge project successfully established its Azure storage and data ingestion foundation and generated downstream curated datasets and analytical outputs. Patient CDC events were also processed into a reported historical output.

The testing results document the implemented functionality, successful validations, identified issues and remaining verification tasks. This report provides an evidence-based summary of the Day 08 project implementation.
