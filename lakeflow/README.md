# Lakeflow pipeline

Store the exported, actual Lakeflow Spark Declarative Pipelines source here.

## Required before publishing

- Export the pipeline source from the Databricks workspace.
- Replace `hospital_pipeline.py` with the actual exported implementation.
- Document the source tables, target tables, expectations, and refresh behavior.
- Remove workspace-specific secrets and sensitive paths.
- Confirm that the exported source can be imported or deployed in the intended environment.

The `hospital_pipeline.py` file in this scaffold is a placeholder, not a deployable pipeline.
