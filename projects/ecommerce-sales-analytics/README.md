# E-commerce Sales & Business Intelligence

An end-to-end retail analytics case study using the **UCI Online Retail** transactional dataset. The project demonstrates data cleaning, exploratory analysis, SQL business questions, customer RFM segmentation and Power BI reporting preparation.

## Dataset and attribution

- Source: Daqing Chen, *Online Retail* (2015), UCI Machine Learning Repository.
- DOI: https://doi.org/10.24432/C5BW33
- Official dataset page: https://archive.ics.uci.edu/dataset/352/online%2Bretail
- 541,909 transaction-line records, covering 1 December 2010 to 9 December 2011.
- Currency: GBP (£).
- License: Creative Commons Attribution 4.0 (CC BY 4.0).

The dataset describes a UK-based non-store online retailer selling gifts. It is historical, cross-sectional transaction data—not current market data.

## Business questions

1. How do revenue and order volumes change month to month?
2. Which countries and products contribute the most sales?
3. What is the average order value?
4. How much revenue comes from repeat customers?
5. Which weekdays and hours are busiest?
6. Which customers are recent, warm, at risk or inactive?
7. How significant are returns and cancelled invoices?

## Project structure

See [DATA_DICTIONARY.md](DATA_DICTIONARY.md) for field definitions and the Power BI semantic model. The workflow runs `src/validate_outputs.py` after analysis to reconcile CSV, SQLite and summary totals before publishing the artifact.

- `src/analyze.py` — download, validation, cleaning, EDA, RFM, SQLite and charts.
- `sql/business_questions.sql` — reusable analyst queries.
- `sql/schema.sql` — database table and index reference.
- `powerbi/` — Power Query, DAX and dashboard build specification.
- `.github/workflows/ecommerce-analysis.yml` — reproducible GitHub Actions run.
- `outputs/` — generated CSVs, SQLite database, chart images and data-quality summary (download from Actions artifact).

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analyze.py
```

The script downloads the official UCI workbook when it is not present locally. Generated outputs are written to `outputs/`.

## Revenue and data-quality definitions

- Sales revenue = positive quantity × positive unit price on non-cancelled invoices.
- Invoice numbers beginning with `C` are treated as cancellations and excluded from sales.
- Negative-quantity rows and cancellation lines are reported separately as return/cancellation activity. They are not silently mixed into sales revenue.
- Rows without a customer ID remain in overall sales reporting but are excluded from customer-level RFM calculations.
- Revenue is not profit: the source does not provide cost of goods, shipping expense, tax or marketing spend.
- Average order value is calculated from invoice-level revenue, not from average line-item price.
- Customer RFM labels use recency bands for exploration; they are not validated propensity predictions.

## Verified results

See [verified findings](INSIGHTS.md) for the actual figures from the successful automated run, including data-quality coverage, sales concentration and caveats. The run produced 13 output files in its downloadable Actions artifact.

## Power BI

Use `outputs/cleaned_sales.csv` as the fact table. Open `powerbi/transform.m` and update the local file path. Add measures from `powerbi/measures.dax`. Follow `powerbi/dashboard_spec.md` to build a three-page report: Executive Overview, Product & Geography, and Customer Behaviour.

## Automated run

Open the repository Actions tab and run **E-commerce sales analysis**. The workflow downloads the official dataset, runs the pipeline and uploads an `ecommerce-sales-analysis-results` artifact for 30 days.

## Limitations

This dataset ends in December 2011 and is not representative of current e-commerce patterns. The data has no product costs, so profit and margin cannot be calculated. The project is a portfolio analysis, not a live retailer dashboard or forecast.

## Skills demonstrated

Python · Pandas · Data cleaning · EDA · SQL · SQLite · KPI design · Customer segmentation · Power BI · Reproducible analysis · Business communication
