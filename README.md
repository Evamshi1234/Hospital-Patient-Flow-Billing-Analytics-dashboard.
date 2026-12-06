# Hospital Patient Flow & Billing Analytics

An end-to-end healthcare analytics and data engineering project designed to organize hospital operational data into trusted analytical datasets and dashboard-ready outputs.

> **Implementation note:** Replace the clearly marked placeholders in this repository with the actual Databricks exports, table names, schemas, SQL, and dashboard assets from your workspace. Do not publish patient-identifiable or confidential healthcare information.

## Project overview

The project follows a Medallion Architecture to process hospital data through three logical layers:

- **Bronze:** Raw source ingestion for Patients, Appointments, Admissions, and Billing.
- **Silver:** Data validation, standardization, quality checks, and curated records.
- **Gold:** Business-ready analytical datasets for patient, appointment, admission, and billing analysis.

The processed data can be consumed by a Databricks AI/BI dashboard to support operational monitoring and decision-making.

## Data domains

| Domain | Purpose | Example analysis |
|---|---|---|
| Patients | Patient master information | Patient demographics and patient counts |
| Appointments | Scheduled and completed visits | Appointment volume, status, and trends |
| Admissions | Inpatient flow | Admissions, discharges, and length of stay |
| Billing | Hospital charges and payments | Revenue, outstanding balances, and payment trends |

The exact fields and business definitions must match the source data dictionary in `documentation/data_dictionary.md`.

## Architecture

![Hospital Medallion Architecture](architecture/hospital_medallion_architecture.png)

See [Medallion Architecture](documentation/medallion_architecture.md) and [Project Workflow](documentation/project_workflow.md) for details.

## Repository structure

```text
Hospital-Patient-Flow-Billing-Analytics/
├── README.md
├── .gitignore
├── requirements.txt
├── architecture/
├── data/
├── notebooks/
├── lakeflow/
├── workflows/
├── sql/
├── dashboard/
├── documentation/
└── screenshots/
```

See the individual folder README files and documentation for usage.

## Technology stack

- Databricks
- Apache Spark / PySpark
- SQL
- Delta Lake / Medallion Architecture
- Lakeflow Spark Declarative Pipelines (SDP)
- Databricks Workflows
- Databricks AI/BI Dashboards

Only retain technologies that are actually used in your implementation.

## Pipeline stages

1. **Bronze ingestion:** Load the four source datasets into raw Delta tables.
2. **Silver validation:** Apply schema, null, duplicate, and business-rule checks.
3. **Silver transformation:** Standardize and curate accepted records; isolate rejected records where applicable.
4. **Gold analytics:** Create analytical outputs for patient, appointment, admission, and billing reporting.
5. **Dashboard:** Connect the Gold outputs to the dashboard and validate displayed metrics.

## Dashboard

Place the dashboard export and presentation assets in `dashboard/`. Add screenshots for all three pages and a PDF preview if those exports are available. The JSON filename in this repository is a placeholder until you export the actual dashboard definition from Databricks.

## Reproducing the project

1. Review `data/README.md` and `documentation/data_dictionary.md`.
2. Configure the Databricks catalog, schema, storage locations, and permissions for your environment.
3. Import or run the notebooks in `notebooks/`, or deploy the actual Lakeflow pipeline from `lakeflow/`.
4. Configure the Databricks Workflow using `workflows/workflow_configuration.md`.
5. Run the SQL scripts in `sql/` after replacing template sections with your verified table definitions and queries.
6. Connect the Gold tables to the dashboard and validate the results.

## Data privacy and security

- Do not commit real patient names, phone numbers, email addresses, addresses, medical record numbers, or other identifiable health information.
- Do not commit access tokens, passwords, workspace secrets, connection strings, or service-principal credentials.
- Use synthetic, anonymized, or approved sample data for demonstrations.
- Confirm that screenshots do not expose sensitive records or workspace credentials.

## Project evidence

Add genuine execution screenshots to `screenshots/`:
- Bronze, Silver, and Gold layer results
- Lakeflow pipeline run
- Workflow run
- Dashboard overview

Do not use placeholder screenshots as evidence of successful execution.

## Current repository status

This package provides the repository structure and documentation templates. Replace template notebook and SQL files with the actual, tested project implementation before presenting the repository as a completed deployment.
