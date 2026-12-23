# Power BI report — Churn Intelligence

**Design:** premium midnight-navy canvas, mint primary accent, restrained secondary colors. Use 16:9 pages (1280 × 720), 24 px margins, consistent gutters, Aptos typography and minimal borders.

## Data model
- One fact table: `telco_churn`.
- Import using `transform.m` (Power Query M) or Text/CSV. The query types columns, removes blank customer IDs, deduplicates customer IDs, adds tenure band and numeric churn flag.
- Import `measures.dax`. Format churn and retention measures as Percentage (1 decimal), charges as currency, tenure as decimal.
- Import `theme.json` via View → Themes → Browse for themes.
- Keep customerID as a unique key, never as a chart dimension.

## Page 1 — Executive overview
Header: **CUSTOMER INTELLIGENCE / TELCO CHURN**.
KPI cards: Customers, Churned Customers, Churn Rate, Average Tenure, Average Monthly Charges.
Visuals: customers by Contract and Churn; churn rate by Tenure Band; churn rate by InternetService; detail table with Customers, Churned Customers and Churn Rate.
Slicers: Contract, InternetService, PaymentMethod, SeniorCitizen.

## Page 2 — Churn drivers
Visuals: churn rate by Contract; PaymentMethod; TechSupport and OnlineSecurity matrix; Tenure Band; segment table with customer count, churn count, churn rate and percentage-point difference from overall. Always show segment volume beside rate.

## Page 3 — Model performance
Compare Logistic Regression and Random Forest on ROC-AUC, recall, precision and F1.
- Logistic Regression: ROC-AUC 0.8413; recall 0.7834; precision 0.5043; F1 0.6136.
- Random Forest: ROC-AUC 0.8348; recall 0.7059; precision 0.5344; F1 0.6083.
- Logistic Regression confusion matrix: TN 747, FP 288, FN 81, TP 293.
- Test set: 1,409 rows; stratified 80/20 split; random_state=42.
- Fixed experiment metrics must not respond to customer segment slicers.

## Footer on every page
“Source: IBM Telco Customer Churn sample (fictional provider). Cross-sectional sample; descriptive associations are not causal. Model metrics represent one stratified random holdout run and require temporal validation before deployment.”

## Quality checks
- Verify 7,043 records, 1,869 churned, 26.54% churn.
- Confirm 11 blank TotalCharges values remain blank.
- Use labels and avoid red/green-only encoding.
- Validate slicer behavior and fixed model metric cards before export.
