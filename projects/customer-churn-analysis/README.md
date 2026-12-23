# Customer Churn Analysis & Prediction

> **Portfolio case study · Public IBM sample dataset · Educational use**

An end-to-end customer analytics and machine-learning project using IBM's Telco Customer Churn sample. The workflow covers data acquisition, data-quality checks, exploratory analysis, SQL questions, a leakage-aware preprocessing pipeline, model comparison, evaluation and retention-oriented interpretation.

## Dataset and source

- **Source:** [IBM Telco Customer Churn sample](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv)
- **Direct CSV:** [Download from IBM's repository](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv)
- **Records:** 7,043 customer rows; 21 columns in the source snapshot.
- **Target:** `Churn` (Yes / No).
- The source describes a fictional telecommunications company. The raw data is downloaded at runtime and is not committed here.
- The IBM source repository is archived/read-only. Review its repository terms before reuse beyond an educational portfolio.

## Questions explored

1. What is the overall churn rate and how does it differ by contract type?
2. How are tenure, monthly charges and service mix associated with churn?
3. Which customer segments have higher churn proportions?
4. How well can baseline Logistic Regression and Random Forest distinguish churners on a held-out test set?
5. Which evaluation metric is most useful when the business wants to identify at-risk customers?

## Project layout

```text
customer-churn-analysis/
├── data/raw/                 # downloaded data; git-ignored
├── outputs/                  # generated tables and plots; git-ignored
├── sql/analysis.sql
├── src/download_data.py
├── src/analyze.py
├── src/train.py
├── requirements.txt
└── README.md
```

## Run locally

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/download_data.py
python src/analyze.py
python src/train.py
```

The download script verifies the expected SHA-256 digest. It fails rather than silently accepting a changed source file.

## Methodology

- Preserve the raw source file; clean a separate in-memory copy.
- Convert `TotalCharges` to numeric and report rows affected by conversion.
- Validate duplicate customer IDs, missing values and target labels.
- Exclude `customerID` from predictors.
- Use stratified train/test split and a scikit-learn Pipeline with imputation and one-hot encoding fitted on training data only.
- Compare a majority-class baseline, Logistic Regression and Random Forest.
- Report confusion matrix, precision, recall, F1 and ROC-AUC. Select a threshold only on validation data if tuning is added.

## Verified model results — 23 December 2026

The GitHub Actions run completed successfully (run ID `51288898206`). The results below were read from the uploaded workflow artifact, generated with a stratified 80/20 split and random state 42.

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 73.81% | 50.43% | **78.34%** | **61.36%** | **0.8413** |
| Random Forest | **75.87%** | **53.44%** | 70.59% | 60.83% | 0.8348 |
| Majority baseline | 73.46% | 0.00% | 0.00% | 0.00% | 0.5000 |

**Selected interpretation:** Logistic Regression has the higher recall and ROC-AUC in this run, while Random Forest has higher accuracy and precision. If the use case is to flag more customers who may churn, Logistic Regression is the more recall-oriented candidate at this default threshold. Its precision of about 50% means many flagged customers did not churn in the held-out sample; outreach capacity and intervention cost matter.

### Logistic Regression confusion matrix

| Actual / Predicted | No churn | Churn |
|---|---:|---:|
| No churn | 747 | 288 |
| Churn | 81 | 293 |

The test set contains 1,409 records (374 churn cases). At this threshold, the model identified 293 of 374 churn cases and incorrectly flagged 288 non-churn cases.

### Data-quality result

The source snapshot contained 7,043 records. The data-quality report found 11 missing values in `TotalCharges` (0.16%); the model pipeline imputes numeric missing values using the training-set median. No other missing fields were reported by this run.

**Important limitations:** These are one-run holdout metrics, not proof of future performance. The baseline accuracy is deceptively high because the majority class dominates; compare recall, F1 and ROC-AUC as well. No hyperparameter tuning or threshold optimization was performed. Use temporal validation and calibration before any real deployment. Predictions are not causal explanations and should not trigger customer actions without human review.

**Run provenance:** [GitHub Actions run #51288898206](https://github.com/akashjaiswal488/akashjaiswal488/actions/runs/51288898206). Download the `customer-churn-analysis-results` artifact for generated charts, CSV reports and fitted pipelines. Artifacts expire after 30 days.

## Interpretation and limitations

This is a cross-sectional labelled sample, not a time-series of monthly customer snapshots. A random held-out test split estimates performance on similar records; it does not prove future-month performance or causation. Churn predictions are prioritization signals, not reasons to treat customers differently without review. Evaluate recall alongside precision because unnecessary retention outreach has a cost. Avoid claiming a retention campaign will reduce churn unless tested with an appropriate experiment.

## Interactive browser dashboard

Open [`dashboard/index.html`](dashboard/index.html) through GitHub Pages. The dashboard loads the IBM sample CSV in the browser and provides customer KPIs, segment filters, churn breakdowns, monthly-charge analysis and fixed model evaluation results. Internet access is required. It is a browser-based companion, not a native Power BI report.

## Automated training

A GitHub Actions workflow is included at `.github/workflows/customer-churn-analysis.yml`. The verified run [#51288898206](https://github.com/akashjaiswal488/akashjaiswal488/actions/runs/51288898206) completed successfully and uploaded generated outputs and fitted models as a 30-day artifact.

## Power BI report kit

The [`powerbi/`](powerbi/) folder contains a Power Query transformation, DAX measures, theme, model evaluation tables, three-page report specification and build checklist. The native `.pbix` file still needs to be created and validated in Power BI Desktop.

## Dashboard suggestions

- Executive: customers, churned customers, churn rate, average tenure and monthly charges.
- Drivers: churn rate by contract, tenure band, payment method and internet service.
- Model: confusion matrix, ROC curve, precision-recall trade-off and feature importance.

## Skills demonstrated

Python · Pandas · SQL · Data quality · EDA · Classification · scikit-learn Pipelines · Model evaluation · Business interpretation · Reproducible workflows

## Project status

Source code and reproducible workflow are provided. The GitHub Actions workflow has completed successfully and the verified model results are documented above. The native Power BI `.pbix` report remains a local build step.
