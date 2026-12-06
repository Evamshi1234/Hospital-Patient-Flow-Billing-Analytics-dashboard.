# Hospital Analytics Dashboard Design

The dashboard uses Databricks AI/BI Dashboards and consumes Gold datasets.

## Page 1 — Appointment Experience

**Dataset:** `gold_appointment_performance`

**KPI cards:**
- Total Appointments
- Completed Appointments
- No-show Rate %
- Average Wait Minutes

**Charts:**
- Daily appointments trend — line chart
- No-show rate by department — bar chart
- Average wait by branch — bar chart
- Appointment status split — donut chart

**Filters:** Appointment date, branch, department.

## Page 2 — Doctors and Bed Use

**Datasets:** `gold_doctor_workload`, `gold_bed_utilization`

**KPI cards:**
- Total Doctors
- Average Consultation Minutes
- Total Admissions
- Average Length of Stay (hours)

**Charts:**
- Doctor workload — bar chart
- Completion rate by department — column chart
- Admissions by ward type — donut chart
- Average length of stay by ward type — bar chart

**Filters:** Branch, department, doctor, ward type.

## Page 3 — Billing and Collections

**Dataset:** `gold_billing_summary`

**KPI cards:**
- Total Billed
- Insurance Covered
- Patient Paid
- Outstanding Amount
- Collection Rate %

**Charts:**
- Billing trend by date — line chart
- Outstanding amount by branch — bar chart
- Collection rate by insurance type — bar or donut chart
- Billing by bill type — column chart

**Filters:** Bill date, branch, bill type, insurance type.

## Filter behaviour

Only configure filters against datasets that contain the corresponding field. Appointment date should not be expected to filter billing data; billing has its own bill date.

## Visual theme

Recommended light theme:
- Canvas: `#F8FAFC`
- Widget: `#FFFFFF`
- Primary text: `#0F172A`
- Secondary text: `#64748B`
- Borders: `#E2E8F0`
- Primary chart blue: `#2563EB`
- Secondary teal: `#0D9488`
- Highlight amber: `#F59E0B`

## Exported artifacts to add

- `hospital_analytics.lvdash.json` — editable dashboard export.
- `exports/hospital_analytics.pdf` — three-page published PDF.
- `../assets/screenshots/` — one screenshot per dashboard page.
