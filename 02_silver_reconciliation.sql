SELECT 'Patients' AS dataset,
       (SELECT COUNT(*) FROM healthcare.default.bronze_patients) AS bronze_records,
       (SELECT COUNT(*) FROM healthcare.default.silver_patients) AS valid_records,
       (SELECT COUNT(*) FROM healthcare.default.silver_patients_rejected) AS rejected_records
UNION ALL
SELECT 'Appointments',
       (SELECT COUNT(*) FROM healthcare.default.bronze_appointments),
       (SELECT COUNT(*) FROM healthcare.default.silver_appointments),
       (SELECT COUNT(*) FROM healthcare.default.silver_appointments_rejected)
UNION ALL
SELECT 'Admissions',
       (SELECT COUNT(*) FROM healthcare.default.bronze_admissions),
       (SELECT COUNT(*) FROM healthcare.default.silver_admissions),
       (SELECT COUNT(*) FROM healthcare.default.silver_admissions_rejected)
UNION ALL
SELECT 'Billing',
       (SELECT COUNT(*) FROM healthcare.default.bronze_billing),
       (SELECT COUNT(*) FROM healthcare.default.silver_billing),
       (SELECT COUNT(*) FROM healthcare.default.silver_billing_rejected);

-- Rejection-reason analysis: split semicolon-separated codes into individual reason rows.
SELECT dataset, reason_code, COUNT(*) AS reason_occurrences
FROM (
    SELECT 'Patients' AS dataset, EXPLODE(SPLIT(validation_reason, ';')) AS reason_code
    FROM healthcare.default.silver_patients_rejected
    UNION ALL
    SELECT 'Appointments', EXPLODE(SPLIT(validation_reason, ';'))
    FROM healthcare.default.silver_appointments_rejected
    UNION ALL
    SELECT 'Admissions', EXPLODE(SPLIT(validation_reason, ';'))
    FROM healthcare.default.silver_admissions_rejected
    UNION ALL
    SELECT 'Billing', EXPLODE(SPLIT(validation_reason, ';'))
    FROM healthcare.default.silver_billing_rejected
) r
GROUP BY dataset, reason_code
ORDER BY dataset, reason_occurrences DESC;
