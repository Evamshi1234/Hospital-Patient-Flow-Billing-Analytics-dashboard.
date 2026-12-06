# Databricks notebook source
# 01 - Bronze ingestion
#
# Replace the configuration values and source paths with the actual project values.
# Do not run until source paths, catalog/schema, and table names are verified.

# COMMAND ----------
from pyspark.sql import functions as F

# TODO: Configure these values for your Databricks environment.
CATALOG = "<catalog_name>"
SCHEMA = "<schema_name>"
SOURCE_PATHS = {
    "patients": "<patients_source_path>",
    "appointments": "<appointments_source_path>",
    "admissions": "<admissions_source_path>",
    "billing": "<billing_source_path>",
}

# COMMAND ----------
def ingest_to_bronze(source_path: str, target_table: str):
    """Read a source file and append ingestion metadata before writing a Bronze Delta table."""
    if source_path.startswith("<"):
        raise ValueError(f"Configure the source path for {target_table} before execution.")

    df = (spark.read
          .option("header", True)
          .option("inferSchema", True)
          .csv(source_path)
          .withColumn("_ingested_at", F.current_timestamp())
          .withColumn("_source_file", F.input_file_name()))

    (df.write
       .format("delta")
       .mode("append")
       .option("mergeSchema", "true")
       .saveAsTable(f"{CATALOG}.{SCHEMA}.{target_table}"))

    return df.count()

# COMMAND ----------
# Uncomment after configuring the source paths and target table names.
# for domain, path in SOURCE_PATHS.items():
#     row_count = ingest_to_bronze(path, f"bronze_{domain}")
#     print(f"Loaded {row_count} rows into bronze_{domain}")
