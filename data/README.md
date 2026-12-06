# Data

This folder documents the project inputs. Keep raw healthcare data outside the public repository unless it is synthetic, anonymized, and approved for publication.

## Source datasets

| Source | Description | Typical role |
|---|---|---|
| Patients | Patient master records | Patient-level analysis |
| Appointments | Appointment and visit records | Patient flow and scheduling analysis |
| Admissions | Inpatient admission and discharge records | Admission and length-of-stay analysis |
| Billing | Charges, payments, and billing records | Revenue and outstanding balance analysis |

Update this table with the actual filenames, formats, row counts, and refresh frequency.

## Data handling

1. Store source data in an approved Databricks Volume or cloud storage location.
2. Validate schema and data types during ingestion.
3. Keep credentials and sensitive patient data out of Git.
4. Use synthetic or de-identified samples for public demonstrations.
