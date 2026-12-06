-- Appointment counts must reconcile.
SELECT
    (SELECT COUNT(*) FROM healthcare.default.silver_appointments) AS silver_appointments,
    (SELECT SUM(total_appointments) FROM healthcare.default.gold_appointment_performance) AS gold_appointment_performance,
    (SELECT SUM(total_appointments) FROM healthcare.default.gold_doctor_workload) AS gold_doctor_workload;

-- Admission counts must reconcile.
SELECT
    (SELECT COUNT(*) FROM healthcare.default.silver_admissions) AS silver_admissions,
    (SELECT SUM(total_admissions) FROM healthcare.default.gold_bed_utilization) AS gold_admissions;

-- Billing amount must reconcile. LEFT JOIN in Gold must preserve all valid billing rows.
SELECT
    (SELECT ROUND(SUM(total_amount), 2) FROM healthcare.default.silver_billing) AS silver_billed_amount,
    (SELECT ROUND(SUM(total_billed_amount), 2) FROM healthcare.default.gold_billing_summary) AS gold_billed_amount;

-- Gold table previews.
SELECT * FROM healthcare.default.gold_appointment_performance LIMIT 20;
SELECT * FROM healthcare.default.gold_doctor_workload ORDER BY total_appointments DESC LIMIT 20;
SELECT * FROM healthcare.default.gold_bed_utilization ORDER BY admission_date DESC LIMIT 20;
SELECT * FROM healthcare.default.gold_billing_summary ORDER BY total_billed_amount DESC LIMIT 20;
