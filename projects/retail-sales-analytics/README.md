# Retail Sales Analytics | End-to-End Case Study

> **Portfolio project · Synthetic dataset · INR**

An end-to-end analytics case study demonstrating a practical analyst workflow: define business questions, validate source data, calculate commercial KPIs, investigate sales performance with Python and SQL, and translate findings into dashboard-ready outputs.

## Dataset and transparency

The included 120-row order dataset is **synthetic and generated for this portfolio project**. It contains no real customer or company information. It is deliberately small enough to inspect and reproduce. Do not interpret its results as market research or real business performance.

## Business questions

1. What are net sales, order volume, units sold and average order value?
2. How does revenue change month over month?
3. Which regions, categories and customer segments contribute most?
4. What share of customers place repeat orders?
5. How do discounts and payment methods vary across the sample?

## Project structure

```text
retail-sales-analytics/
├── data/retail_orders.csv
├── notebooks/                 # space for exploratory notebook
├── outputs/                    # generated CSV summaries and PNG charts
├── powerbi/                    # DAX measures and dashboard build guide
├── sql/analysis.sql
├── src/analyze_sales.py
├── requirements.txt
└── README.md
```

## Reproduce the analysis

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analyze_sales.py
```

Run the SQL in `sql/analysis.sql` after importing the CSV into a table named `retail_orders`. The monthly date expression uses SQLite syntax; replace `strftime('%Y-%m', order_date)` with your database's date-format function if using PostgreSQL.

## Metrics and definitions

- **Gross sales** = quantity × unit price.
- **Discount amount** = gross sales × discount percentage.
- **Net sales** = gross sales − discount amount.
- **Average order value (AOV)** = net sales ÷ distinct orders.
- **Repeat customer** = customer with more than one distinct order in the dataset.

## Power BI starter\n\nA dashboard specification and DAX measures are included in `powerbi/`. They are implementation guidance; a finished `.pbix` file is not included.\n\n## Suggested dashboard pages

1. **Executive overview:** net sales, orders, AOV, units sold and monthly trend.
2. **Product & region:** category and regional sales contribution, ranking and filters.
3. **Customer insights:** segment mix, repeat vs one-time customers and payment mix.

## Quality checks to extend

- Check nulls, duplicate order IDs, invalid dates and negative values.
- Confirm discount percentages are between 0% and 100%.
- Reconcile line-level net sales to the executive KPI total.
- Document assumptions and distinguish correlation from causation.

## Skills demonstrated

Python · Pandas · SQL · KPI design · Data validation · Exploratory analysis · Business interpretation · Dashboard planning · Reproducible documentation

## Next improvements

Add a Power BI dashboard, automated data-quality tests, a notebook with visual EDA, and a short findings memo. These are intentionally listed as future enhancements rather than claimed as completed deliverables.
