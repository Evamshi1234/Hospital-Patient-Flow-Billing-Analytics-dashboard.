# Data Dictionary

The source project contains four synthetic CSV datasets covering January–June 2026.

## patients.csv — 606 rows, 7 business columns

| Column | Meaning |
|---|---|
| patient_id | Unique patient identifier |
| patient_name | Patient name |
| gender | MALE, FEMALE or OTHER |
| date_of_birth | Date of birth |
| city | Patient city |
| insurance_type | PRIVATE, GOVERNMENT, CORPORATE or SELF_PAY |
| registration_date | Patient registration date |

## appointments.csv — 3,008 rows, 13 business columns

| Column | Meaning |
|---|---|
| appointment_id | Unique appointment identifier |
| patient_id | Patient identifier |
| branch_id | Hospital branch identifier |
| branch_name | Hospital branch name |
| department | Medical department |
| doctor_id | Doctor identifier |
| doctor_name | Doctor name |
| appointment_date | Appointment date |
| scheduled_time | Scheduled appointment timestamp |
| check_in_time | Patient check-in timestamp (completed visits) |
| consultation_start | Consultation start timestamp (completed visits) |
| consultation_end | Consultation end timestamp (completed visits) |
| appointment_status | COMPLETED, NO_SHOW or CANCELLED |

## admissions.csv — 704 rows, 10 business columns

| Column | Meaning |
|---|---|
| admission_id | Unique admission identifier |
| patient_id | Patient identifier |
| appointment_id | Related appointment; optional for emergency admissions |
| branch_id | Hospital branch identifier |
| branch_name | Hospital branch name |
| ward_type | GENERAL, ICU, MATERNITY, PEDIATRIC or SURGICAL |
| bed_id | Bed identifier |
| admission_time | Admission timestamp |
| discharge_time | Discharge timestamp; empty while still admitted |
| admission_status | ADMITTED or DISCHARGED |

## billing.csv — 2,800 rows, 12 business columns

| Column | Meaning |
|---|---|
| bill_id | Unique bill identifier |
| patient_id | Patient identifier |
| branch_id | Hospital branch identifier |
| branch_name | Hospital branch name |
| appointment_id | Appointment billed for consultation bills |
| admission_id | Admission billed for admission bills |
| bill_date | Bill date |
| bill_type | CONSULTATION or ADMISSION |
| total_amount | Total bill amount |
| insurance_covered | Amount covered by insurance |
| amount_paid | Amount paid by patient |
| payment_status | PAID, PARTIAL or UNPAID |

## Relationships

- `patients.patient_id` → `appointments.patient_id`
- `patients.patient_id` → `admissions.patient_id`
- `patients.patient_id` → `billing.patient_id`
- `appointments.appointment_id` → `admissions.appointment_id`
- `appointments.appointment_id` → `billing.appointment_id`
- `admissions.admission_id` → `billing.admission_id`

A patient can have multiple appointments, admissions and bills. Emergency admissions may not have an appointment. Consultation bills require an appointment reference; admission bills require an admission reference.

## Ingestion metadata

Bronze tables add `ingestion_timestamp` and `source_file_name` in addition to the source business columns.
