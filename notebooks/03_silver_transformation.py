# Databricks notebook source
# 03 - Silver transformation
#
# Replace the examples with the actual standardization and business rules.

# COMMAND ----------
from pyspark.sql import functions as F

CATALOG = "<catalog_name>"
SCHEMA = "<schema_name>"

# COMMAND ----------
def add_processing_metadata(df):
    return df.withColumn("_processed_at", F.current_timestamp())

# COMMAND ----------
# TODO:
# 1. Read validated Silver records.
# 2. Standardize column names, dates, categories, and status values.
# 3. Apply documented deduplication and business rules.
# 4. Write curated Silver Delta tables.
# 5. Record rejected rows and quality metrics where applicable.
