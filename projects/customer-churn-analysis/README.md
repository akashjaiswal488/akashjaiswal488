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

## Interpretation and limitations

This is a cross-sectional labelled sample, not a time-series of monthly customer snapshots. A random held-out test split estimates performance on similar records; it does not prove future-month performance or causation. Churn predictions are prioritization signals, not reasons to treat customers differently without review. Evaluate recall alongside precision because unnecessary retention outreach has a cost. Avoid claiming a retention campaign will reduce churn unless tested with an appropriate experiment.

## Interactive browser dashboard\n\nOpen [`dashboard/index.html`](dashboard/index.html) through GitHub Pages or serve the project folder locally. It loads the IBM sample CSV in the browser and renders customer KPIs and churn breakdowns. Internet access is required. It is a browser-based companion, not a native Power BI report.\n\n## Automated training\n\nA GitHub Actions workflow is included at `.github/workflows/customer-churn-analysis.yml`. Open the repository's **Actions** tab, choose **Customer churn analysis**, then select **Run workflow** to download and verify the dataset, run EDA, train the models, and upload the outputs and model files as a 30-day workflow artifact. GitHub may require Actions to be enabled for the repository.\n\n## Dashboard suggestions

- Executive: customers, churned customers, churn rate, average tenure and monthly charges.
- Drivers: churn rate by contract, tenure band, payment method and internet service.
- Model: confusion matrix, ROC curve, precision-recall trade-off and feature importance.

## Skills demonstrated

Python · Pandas · SQL · Data quality · EDA · Classification · scikit-learn Pipelines · Model evaluation · Business interpretation · Reproducible workflows

## Project status

Source code and reproducible workflow are provided. Model metrics and charts are generated locally when the pipeline is run; no performance results are claimed until that run has been completed.
