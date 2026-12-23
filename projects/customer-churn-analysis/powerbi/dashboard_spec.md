# Power BI dashboard build specification

This is a dashboard blueprint and DAX starter, not a finished PBIX file.

## Model setup

1. Import the downloaded IBM CSV as `telco_churn`.
2. Set `TotalCharges` and `MonthlyCharges` to decimal numbers; set `tenure` to whole number.
3. Set `Churn` to text. Review blank TotalCharges rows rather than silently changing the source.
4. Add measures from `measures.dax`.

## Page 1 — Executive overview

- Cards: Customers, Churned Customers, Churn Rate, Average Tenure, Average Monthly Charges.
- Bar chart: customers by Contract and Churn.
- Slicers: Contract, InternetService, PaymentMethod, SeniorCitizen.

## Page 2 — Churn drivers

- Churn rate by tenure band.
- Churn rate by PaymentMethod and InternetService.
- Churn rate by TechSupport and OnlineSecurity.
- Show customer counts beside rates to avoid misleading small groups.

## Page 3 — Model evaluation

- Confusion matrix from the locally generated model output.
- Precision, recall, F1 and ROC-AUC cards.
- Clearly state test-set size, split method, model and classification threshold.

## Footnote

IBM sample dataset for a fictional telecom provider. Cross-sectional data; associations are not causal effects and model scores do not guarantee future performance.
