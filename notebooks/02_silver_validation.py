# Databricks notebook source
# 02 - Silver validation
#
# Template only. Add validation rules that reflect the actual source schemas
# and approved business definitions. Do not assume column names.

# COMMAND ----------
from pyspark.sql import functions as F

CATALOG = "<catalog_name>"
SCHEMA = "<schema_name>"

# COMMAND ----------
def validate_required_columns(df, required_columns):
    missing = [c for c in required_columns if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df

def split_valid_rejected(df, required_columns):
    """Example null validation; extend with domain-specific business rules."""
    validate_required_columns(df, required_columns)
    condition = F.lit(True)
    for column in required_columns:
        condition = condition & F.col(column).isNotNull()
    valid = df.filter(condition)
    rejected = df.filter(~condition)
    return valid, rejected

# COMMAND ----------
# TODO: Load each Bronze table, define required columns, and write valid/rejected
# outputs to the actual Silver tables. Add duplicate, range, referential, and
# date-consistency checks where appropriate.
