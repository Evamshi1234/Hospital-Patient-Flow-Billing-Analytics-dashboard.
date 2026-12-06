# Databricks notebook source
from pyspark.sql import functions as F

CATALOG = "healthcare"
SCHEMA = "default"

TABLES = {
    "Bronze": [
        "bronze_patients", "bronze_appointments", "bronze_admissions", "bronze_billing"
    ],
    "Silver Validated": [
        "silver_patients_validated", "silver_appointments_validated",
        "silver_admissions_validated", "silver_billing_validated"
    ],
    "Silver Valid": [
        "silver_patients", "silver_appointments", "silver_admissions", "silver_billing"
    ],
    "Silver Rejected": [
        "silver_patients_rejected", "silver_appointments_rejected",
        "silver_admissions_rejected", "silver_billing_rejected"
    ],
    "Gold": [
        "gold_appointment_performance", "gold_doctor_workload",
        "gold_bed_utilization", "gold_billing_summary"
    ],
}

for layer, table_names in TABLES.items():
    print(f"\\n{layer}")
    for table_name in table_names:
        full_name = f"{CATALOG}.{SCHEMA}.{table_name}"
        count = spark.table(full_name).count()
        print(f"{full_name}: {count:,} rows")

# Explicit Silver reconciliations
expected = {
    "patients": (606, 580, 26),
    "appointments": (3008, 2958, 50),
    "admissions": (704, 676, 28),
    "billing": (2800, 2757, 43),
}

results = []
for name, (expected_bronze, expected_valid, expected_rejected) in expected.items():
    bronze = spark.table(f"{CATALOG}.{SCHEMA}.bronze_{name}").count()
    valid = spark.table(f"{CATALOG}.{SCHEMA}.silver_{name}").count()
    rejected = spark.table(f"{CATALOG}.{SCHEMA}.silver_{name}_rejected").count()
    passed = (bronze == valid + rejected) and (bronze, valid, rejected) == (
        expected_bronze, expected_valid, expected_rejected
    )
    results.append((name, bronze, valid, rejected, passed))

reconciliation = spark.createDataFrame(
    results,
    ["dataset", "bronze_records", "valid_records", "rejected_records", "passed"],
)
display(reconciliation)

failed = [row for row in results if not row[4]]
if failed:
    raise ValueError(f"Silver reconciliation failed: {failed}")

# Gold reconciliation checks
silver_appointments = spark.table(f"{CATALOG}.{SCHEMA}.silver_appointments").count()
gold_appointment = spark.table(f"{CATALOG}.{SCHEMA}.gold_appointment_performance").agg(
    F.sum("total_appointments").alias("n")
).first()["n"]

silver_admissions = spark.table(f"{CATALOG}.{SCHEMA}.silver_admissions").count()
gold_admissions = spark.table(f"{CATALOG}.{SCHEMA}.gold_bed_utilization").agg(
    F.sum("total_admissions").alias("n")
).first()["n"]

silver_billed = spark.table(f"{CATALOG}.{SCHEMA}.silver_billing").agg(
    F.sum("total_amount").alias("n")
).first()["n"]
gold_billed = spark.table(f"{CATALOG}.{SCHEMA}.gold_billing_summary").agg(
    F.sum("total_billed_amount").alias("n")
).first()["n"]

print("Appointment count: Silver =", silver_appointments, "Gold =", gold_appointment)
print("Admission count: Silver =", silver_admissions, "Gold =", gold_admissions)
print("Billed amount: Silver =", silver_billed, "Gold =", gold_billed)

if silver_appointments != gold_appointment:
    raise ValueError("Appointment Gold reconciliation failed")
if silver_admissions != gold_admissions:
    raise ValueError("Admission Gold reconciliation failed")
if abs(float(silver_billed or 0) - float(gold_billed or 0)) > 0.01:
    raise ValueError("Billing Gold reconciliation failed")

print("All configured validation checks passed.")
