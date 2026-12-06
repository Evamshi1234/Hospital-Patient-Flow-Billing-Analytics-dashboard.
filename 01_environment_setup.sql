CREATE CATALOG IF NOT EXISTS healthcare;
CREATE SCHEMA IF NOT EXISTS healthcare.default;
CREATE SCHEMA IF NOT EXISTS healthcare.healthcare_schema;
CREATE VOLUME IF NOT EXISTS healthcare.healthcare_schema.landing;

-- Upload the four CSVs to this Unity Catalog Volume:
-- /Volumes/healthcare/healthcare_schema/landing/
