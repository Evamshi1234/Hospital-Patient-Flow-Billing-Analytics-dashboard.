# Databricks Workflow Configuration

Document the actual Databricks Workflow or Job configuration here.

## Configuration checklist

| Setting | Project value |
|---|---|
| Workflow / Job name | `<actual workflow name>` |
| Workspace | `<workspace identifier; do not include credentials>` |
| Pipeline or notebook tasks | `<actual task names>` |
| Task dependencies | `<actual dependency order>` |
| Schedule / trigger | `<manual, scheduled, or event-based>` |
| Compute configuration | `<cluster or serverless configuration>` |
| Notifications | `<configured notification behavior>` |

## Recommended execution order

1. Bronze ingestion
2. Silver validation
3. Silver transformation
4. Gold analytics
5. Dashboard refresh / validation, if configured

Update this sequence to match the actual job graph. Do not publish tokens, passwords, or secret values.
