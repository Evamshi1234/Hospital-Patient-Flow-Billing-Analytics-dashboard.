# GitHub Upload Guide

Suggested public repository name:

`hospital-patient-flow-billing-analytics`

Suggested description:

`End-to-end Hospital Patient Flow & Billing Analytics Data Engineering Internship Project using Databricks, PySpark, Delta Lake, Auto Loader and the Medallion Architecture.`

## 1. Create the repository

1. Open https://github.com/new.
2. Set the repository name to `hospital-patient-flow-billing-analytics`.
3. Add the description above.
4. Choose Public if you are comfortable sharing the source code and documentation.
5. Do not initialize another README, `.gitignore` or license because these are already included in this folder.
6. Create the repository.

## 2. Extract and open the project

1. Download and extract `Hospital_Patient_Flow_Billing_Analytics_GitHub_Ready.zip`.
2. Open the extracted project folder in VS Code.
3. Review `README.md` and `docs/implementation_status.md`.
4. Add the actual exported Lakeflow source, dashboard JSON, PDF and screenshots when available.

## 3. Initialize Git and push

Open the VS Code terminal in the project root and run:

```bash
git init
git branch -M main
git add .
git status
git commit -m "Initial commit: Hospital analytics data engineering project"
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/hospital-patient-flow-billing-analytics.git
git push -u origin main
```

Replace `<YOUR_GITHUB_USERNAME>` with your GitHub username. GitHub may ask you to authenticate through the browser or Git Credential Manager. Do not put a password or personal access token directly in the remote URL.

## 4. Before making the repository public

- Check that no real patient data or personally identifiable information is present.
- Check that no Databricks tokens, secrets, passwords or workspace credentials are present.
- Add only synthetic CSVs that you have permission to redistribute; the current package intentionally does not include source data.
- Export the actual Lakeflow pipeline file and dashboard assets from Databricks rather than uploading placeholder files as completed deliverables.
- Update `docs/implementation_status.md` after the Lakeflow pipeline and Workflow are actually run successfully.
