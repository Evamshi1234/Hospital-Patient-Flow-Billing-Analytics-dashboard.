# Pipeline Execution Guide

## Before execution

- Confirm catalog, schema, storage paths, and permissions.
- Confirm source data availability and expected schema.
- Confirm the target tables and pipeline configuration.
- Check that no secrets are hard-coded in notebooks or job parameters.

## Execution

1. Open the Databricks Workflow or Lakeflow pipeline.
2. Verify the configured task dependencies.
3. Start a run using the approved environment.
4. Review task-level logs and pipeline event details.
5. Validate Bronze, Silver, and Gold table counts and quality checks.
6. Refresh the dashboard if its data source requires a manual refresh.

## Evidence to capture

Save genuine screenshots of successful pipeline and workflow runs in `screenshots/`.

## Troubleshooting record

For each issue, document the date, failing task, error category, root cause, fix, and rerun result. Remove sensitive values from logs before publishing.
