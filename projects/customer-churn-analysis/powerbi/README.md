# Power BI Desktop implementation

The repository now contains a complete build kit for a three-page report. It is **Power BI-ready source material, not a pre-generated PBIX binary**.

## Build the report

1. Open Power BI Desktop and create a blank report.
2. Choose **Transform data → New source → Blank query → Advanced Editor**.
3. Paste the contents of `transform.m` and rename the query to `telco_churn`.
4. Select **Close & Apply**. The query reads the IBM CSV, applies types, removes blank IDs, deduplicates customer IDs, and adds churn and tenure fields.
5. Import `theme.json` from **View → Themes → Browse for themes**.
6. Add measures from `measures.dax`. Set percentage measures to Percentage with one decimal place.
7. Load `model_comparison.csv` and `logistic_confusion_matrix.csv` as separate tables for the model-evaluation page. These are fixed results from the successful GitHub Actions run, not measures recalculated by slicers.
8. Build the pages using `dashboard_spec.md` and validate with `BUILD_CHECKLIST.md`.
9. Save locally as `customer-churn-analysis.pbix`.

## Source and interpretation

The customer data is IBM's sample for a fictional telecom provider. The model evaluation files report one stratified random 80/20 holdout experiment (random_state 42). Metrics are not guarantees of future performance; temporal validation and calibration are needed before operational use.

## Important

This workflow cannot author or validate the native PBIX file because Power BI Desktop is not available in the GitHub repository runtime. Do not represent the report as a completed PBIX until it has been built, checked and saved in Power BI Desktop.
