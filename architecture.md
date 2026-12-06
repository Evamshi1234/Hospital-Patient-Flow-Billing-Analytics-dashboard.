# Solution Architecture

## End-to-end flow

```mermaid
flowchart TB
    subgraph Source[Source layer]
      P[patients.csv]
      A[appointments.csv]
      AD[admissions.csv]
      B[billing.csv]
    end
    V[Unity Catalog Volume\nhealthcare.healthcare_schema.landing]
    P --> V
    A --> V
    AD --> V
    B --> V
    V --> AL[Auto Loader / cloudFiles]
    AL --> BR[Bronze Delta streaming tables]
    BR --> SI[Silver cleaning and validation]
    SI --> SV[Valid Silver tables]
    SI --> RJ[Rejected Silver tables]
    SV --> GO[Gold business aggregations]
    GO --> DB[Databricks AI/BI Dashboard]
    LF[Lakeflow SDP] -. dataset definitions and execution .-> BR
    LF -. dataset definitions and execution .-> SI
    LF -. dataset definitions and execution .-> GO
    WF[Databricks Workflows] -. orchestration .-> LF
    WF -. post-run validation .-> VAL[Validation notebook]
```

## Layer responsibilities

### Bronze

- Read CSV files with Auto Loader (`cloudFiles`).
- Preserve source columns as strings.
- Add `ingestion_timestamp` and `source_file_name`.
- Persist source records to Delta streaming tables.

### Silver

- Trim and standardize text fields.
- Safely convert dates, timestamps and numeric amounts.
- Detect all occurrences of duplicate business keys.
- Apply dataset-specific validation rules.
- Add `validation_reason` and `record_status`.
- Split into validated, valid and rejected outputs.
- Add `rejected_timestamp` to rejected records.

### Gold

- Aggregate appointments by date, branch and department.
- Aggregate doctor workload by doctor, department and branch.
- Aggregate inpatient activity by admission date, branch and ward.
- Aggregate billing by bill date, branch, bill type and insurance type.

## Unity Catalog locations

Notebook implementation target: `healthcare.default`.

Input volume: `/Volumes/healthcare/healthcare_schema/landing/`.

A separate `healthcare.pipeline_output` schema may be used for isolated pipeline testing. Set one target schema explicitly before pipeline deployment; do not confuse test output with verified notebook output.

## Architecture limitation

The supplied admissions data does not include total bed capacity. Therefore, the project can report distinct beds used, admission counts and stay hours, but cannot derive a true occupancy rate without a separate capacity dataset.
