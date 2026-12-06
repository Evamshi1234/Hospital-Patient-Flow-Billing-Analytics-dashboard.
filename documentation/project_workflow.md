# Project Workflow

## End-to-end flow

1. Source data is made available for Patients, Appointments, Admissions, and Billing.
2. Bronze ingestion stores source records with ingestion metadata.
3. Silver validation checks schema and data quality.
4. Silver transformation standardizes and curates valid records.
5. Gold analytics produces reporting-ready datasets.
6. Databricks AI/BI Dashboard presents the approved metrics.

## Layer responsibilities

| Layer | Responsibility | Expected evidence |
|---|---|---|
| Bronze | Raw ingestion and traceability | Source-to-Bronze row counts |
| Silver | Validation and standardization | Quality metrics and rejected records |
| Gold | Business-level aggregation | Reconciliation and metric checks |
| Dashboard | Visualization and monitoring | Screenshots and validated totals |

Update this workflow to reflect the actual implementation, including any steps performed by Lakeflow SDP or Databricks Workflows.
