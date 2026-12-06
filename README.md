# Hospital Patient Flow & Billing Analytics

## Project Overview

The **Hospital Patient Flow & Billing Analytics** project is an end-to-end data engineering and business intelligence solution developed using **Databricks**. The project focuses on processing hospital operational data, improving data quality, transforming raw records into analytical datasets, and generating meaningful insights through interactive dashboards.

The solution follows the **Medallion Architecture (Bronze, Silver, and Gold)** to organize data processing into structured layers. It integrates patient, appointment, admission, and billing information to support data-driven decision-making in hospital operations.

## Project Objectives

- Build an end-to-end data engineering pipeline using Databricks.
- Ingest hospital operational data from multiple CSV files.
- Implement Bronze, Silver, and Gold data layers.
- Perform data validation, cleansing, and transformation.
- Identify invalid and rejected records.
- Develop analytical datasets for hospital performance monitoring.
- Create interactive dashboards to visualize operational and financial KPIs.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Data Platform | Databricks |
| Programming Language | Python |
| Data Processing | Apache Spark, PySpark |
| Data Storage | Delta Lake |
| Pipeline Architecture | Medallion Architecture |
| Pipeline Development | Lakeflow Spark Declarative Pipelines |
| Workflow Orchestration | Databricks Workflows |
| Query Language | SQL |
| Data Visualization | Databricks AI/BI Dashboards |
| File Format | CSV, Delta |

## Dataset Description

The project uses four major hospital data domains:

| Dataset | Description |
|---|---|
| Patients | Patient demographic and registration information |
| Appointments | Appointment scheduling and status information |
| Admissions | Hospital admission and discharge information |
| Billing | Patient billing and payment information |

*Note: Patient-identifiable and confidential information should be excluded from the public repository.*

## Project Architecture

The project implements the Medallion Architecture with three processing layers.

### 1. Bronze Layer – Raw Data Ingestion

The Bronze layer stores the original hospital datasets with minimal modifications.

**Key activities:**
- Ingest patient, appointment, admission, and billing CSV files.
- Create raw Delta tables.
- Maintain the source data for downstream processing.

### 2. Silver Layer – Data Cleaning and Validation

The Silver layer focuses on improving data quality and consistency.

**Key activities:**
- Validate incoming records.
- Handle missing and inconsistent values.
- Apply data type corrections.
- Separate valid and rejected records.
- Transform raw datasets into structured tables.

### 3. Gold Layer – Business-Level Analytics

The Gold layer contains curated analytical datasets designed for reporting and dashboard development.

**Key activities:**
- Prepare patient analytics.
- Analyze appointment trends.
- Evaluate admission patterns.
- Analyze billing and financial performance.
- Generate datasets for dashboard reporting.

## Data Pipeline Workflow

1. Load source CSV files into Databricks.
2. Ingest raw data into the Bronze layer.
3. Validate and clean data in the Silver layer.
4. Separate valid and rejected records.
5. Transform validated data into Gold analytical tables.
6. Orchestrate pipeline execution using Databricks Workflows.
7. Build interactive dashboards using Databricks AI/BI Dashboards.

## Dashboard & Analytics

The project includes a three-page interactive dashboard designed to monitor hospital operations and financial performance.

**Planned analytical areas:**

- Patient registration and demographic trends.
- Appointment volume and status analysis.
- Hospital admissions and discharge patterns.
- Billing and payment performance.

*Add your actual dashboard screenshots in the `dashboard/` folder after exporting them from Databricks.*

## Repository Structure

```text
Hospital-Patient-Flow-Billing-Analytics/
│
├── README.md
├── .gitignore
├── requirements.txt
│
├── architecture/
│   ├── hospital_medallion_architecture.png
│   └── hospital_data_pipeline_architecture.png
│
├── data/
│   └── README.md
│
├── notebooks/
│   ├── 01_bronze_ingestion.py
│   ├── 02_silver_validation.py
│   ├── 03_silver_transformation.py
│   └── 04_gold_analytics.py
│
├── lakeflow/
│   ├── hospital_pipeline.py
│   └── README.md
│
├── workflows/
│   ├── workflow_configuration.md
│   └── pipeline_execution_guide.md
│
├── sql/
│   ├── 01_bronze_tables.sql
│   ├── 02_silver_tables.sql
│   ├── 03_gold_patient_analytics.sql
│   ├── 04_gold_appointment_analytics.sql
│   ├── 05_gold_admission_analytics.sql
│   └── 06_gold_billing_analytics.sql
│
├── dashboard/
│   ├── README.md
│   ├── dashboard_page_1.png
│   ├── dashboard_page_2.png
│   └── dashboard_page_3.png
│
├── documentation/
│   ├── project_workflow.md
│   ├── data_dictionary.md
│   ├── data_quality.md
│   └── medallion_architecture.md
│
└── screenshots/
    ├── bronze_layer.png
    ├── silver_layer.png
    ├── gold_layer.png
    ├── lakeflow_pipeline.png
    ├── workflow_execution.png
    └── dashboard_overview.png
```

## Architecture Diagrams

### Hospital Data Pipeline Architecture

![Hospital Data Pipeline Architecture](architecture/hospital_data_pipeline_architecture.png)

### Medallion Architecture

![Hospital Medallion Architecture](architecture/hospital_medallion_architecture.png)

## Key Learning Outcomes

- Practical implementation of the Medallion Architecture.
- Experience with PySpark and Delta Lake.
- Understanding data ingestion and transformation pipelines.
- Data quality validation and rejected-record handling.
- Pipeline orchestration using Databricks Workflows.
- Development of business-oriented analytical dashboards.

## Future Enhancements

- Implement incremental data processing.
- Add automated data quality monitoring.
- Integrate real-time hospital event processing.
- Introduce advanced predictive analytics.
- Improve dashboard interactivity and reporting.

## Disclaimer

This project is intended for educational and portfolio purposes. Any publicly shared datasets or screenshots should be anonymized and must not expose confidential patient information.

## Author

**E Vamsi Kumar Goud**

**Domain:** Data Engineering | Data Analytics

**Tools:** Python | SQL | PySpark | Databricks | Power BI

**GitHub:** [Evamshi1234](https://github.com/Evamshi1234)

