# Medallion Architecture

## Bronze
The Bronze layer preserves ingested source records for traceability. The project source domains are Patients, Appointments, Admissions, and Billing.

## Silver
The Silver layer applies validation and transformation rules. Maintain a clear distinction between accepted records and rejected or quarantined records where that pattern is used.

## Gold
The Gold layer contains curated analytical outputs for patient, appointment, admission, and billing analysis. Define each table's grain and metrics in the data dictionary.

## Data flow

Source datasets → Bronze ingestion → Silver validation and transformation → Gold analytics → Databricks AI/BI Dashboard

The diagram in `architecture/hospital_medallion_architecture.png` is a conceptual project diagram. Update it if your deployed pipeline differs.
