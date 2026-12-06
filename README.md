# Databricks Workflows

Expected Workflow name: `healthcare_analytics_workflow`.

Recommended task sequence:

1. **Pipeline task:** run the Hospital Patient Flow & Billing Analytics Lakeflow pipeline.
2. **Validation task:** run `healthcare_validation.py` only after the pipeline task succeeds.

Configure a schedule only after successful manual testing. In Databricks Free Edition, respect the available serverless and concurrency quotas.

The workflow is a deployment/orchestration deliverable separate from the notebook-based transformations. Add a screenshot or exported job configuration after it is created and successfully run.
