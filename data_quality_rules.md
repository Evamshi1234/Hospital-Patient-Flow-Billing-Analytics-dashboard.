# Data Quality Rules

All failed rules for a record are stored in `validation_reason`, separated by semicolons. `record_status` is `VALID` only when no rule fails; otherwise it is `REJECTED`. Every occurrence of a duplicated business key is rejected.

## Patients

- `patient_id` must be present and unique.
- `patient_name` must be present.
- `gender` must be MALE, FEMALE or OTHER.
- `date_of_birth` must parse and must not be in the future.
- `insurance_type` must be PRIVATE, GOVERNMENT, CORPORATE or SELF_PAY.
- `registration_date` must parse.

Reason codes: `MISSING_PATIENT_ID`, `MISSING_PATIENT_NAME`, `INVALID_GENDER`, `INVALID_DATE_OF_BIRTH`, `INVALID_INSURANCE_TYPE`, `INVALID_REGISTRATION_DATE`, `DUPLICATE_PATIENT_ID`.

## Appointments

- Appointment, patient, branch, department and doctor identifiers/attributes required by the project must be present.
- `appointment_date` and `scheduled_time` must parse.
- Status must be COMPLETED, NO_SHOW or CANCELLED.
- Completed visits require valid check-in, consultation start and consultation end timestamps in chronological order.
- `appointment_id` must be unique.

Reason codes: `MISSING_APPOINTMENT_ID`, `MISSING_PATIENT_ID`, `MISSING_BRANCH_ID`, `MISSING_DEPARTMENT`, `MISSING_DOCTOR_ID`, `INVALID_APPOINTMENT_DATE`, `INVALID_SCHEDULED_TIME`, `INVALID_APPOINTMENT_STATUS`, `INVALID_VISIT_TIMES`, `DUPLICATE_APPOINTMENT_ID`.

## Admissions

- Admission, patient, branch and bed identifiers must be present.
- Ward type must be GENERAL, ICU, MATERNITY, PEDIATRIC or SURGICAL.
- `admission_time` must parse.
- Status must be ADMITTED or DISCHARGED.
- A DISCHARGED admission must have `discharge_time` later than `admission_time`.
- An ADMITTED record must not have a discharge timestamp.
- `admission_id` must be unique.
- `appointment_id` is optional for emergency admissions.

Reason codes: `MISSING_ADMISSION_ID`, `MISSING_PATIENT_ID`, `MISSING_BRANCH_ID`, `MISSING_BED_ID`, `INVALID_WARD_TYPE`, `INVALID_ADMISSION_TIME`, `INVALID_ADMISSION_STATUS`, `INVALID_DISCHARGE_TIME`, `DUPLICATE_ADMISSION_ID`.

## Billing

- Bill, patient and branch identifiers must be present.
- `bill_date` must parse.
- Bill type must be CONSULTATION or ADMISSION.
- A consultation bill needs an appointment reference; an admission bill needs an admission reference.
- Total, insurance and patient-paid amounts must be parseable and non-negative.
- Insurance plus patient-paid amounts must not exceed the total.
- Status must be PAID, PARTIAL or UNPAID and match the payment amounts/outstanding balance.
- `bill_id` must be unique.

Reason codes: `MISSING_BILL_ID`, `MISSING_PATIENT_ID`, `MISSING_BRANCH_ID`, `INVALID_BILL_DATE`, `INVALID_BILL_TYPE`, `INVALID_BILL_REFERENCE`, `INVALID_TOTAL_AMOUNT`, `INVALID_INSURANCE_AMOUNT`, `INVALID_PAID_AMOUNT`, `AMOUNT_EXCEEDS_TOTAL`, `INVALID_PAYMENT_STATUS`, `PAYMENT_STATUS_MISMATCH`, `DUPLICATE_BILL_ID`.

For this project, `UNPAID` means patient `amount_paid` is zero and a balance remains, even when insurance has covered part of the bill. `PARTIAL` means the patient has made a payment and a balance remains. `PAID` means no balance remains.

## Reference reconciliation

| Dataset | Bronze | Valid | Rejected |
|---|---:|---:|---:|
| Patients | 606 | 580 | 26 |
| Appointments | 3,008 | 2,958 | 50 |
| Admissions | 704 | 676 | 28 |
| Billing | 2,800 | 2,757 | 43 |

These are project reference counts. Recompute them after changing any validation rule or source file.
