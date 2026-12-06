# Data Quality Rules

Document the rules that are actually implemented. The following are candidate checks, not claims that they already exist.

| Check | Candidate rule | Applied layer | Result handling |
|---|---|---|---|
| Schema validation | Required columns and data types are present | Bronze / Silver | Fail or quarantine |
| Null validation | Required business keys are not null | Silver | Reject or quarantine |
| Duplicate validation | Business key is unique at the documented grain | Silver | Deduplicate or reject |
| Date validation | Dates follow valid chronology and accepted ranges | Silver | Reject or flag |
| Referential validation | Related records reference valid keys | Silver | Reject or flag |
| Reconciliation | Source and target counts/amounts reconcile | Gold | Investigate differences |

For each implemented rule, include the rule ID, SQL/PySpark expression, rejected-row count, and evidence from a successful run.
