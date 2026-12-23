# E-commerce Sales Analytics

A portfolio project exploring the **UCI Online Retail** dataset with a three-page Power BI report. It covers sales performance, product ranking, customer and order patterns, and practical business implications.

> **Revenue is sales value, not profit.** The dataset does not contain product costs or operating expenses, so profit and margin cannot be calculated.

## Business problem

A retailer needs a clear view of sales performance across time, products, countries, and customer activity. This report brings core commercial KPIs together and helps an analyst identify where sales are concentrated, when orders occur, and which products contribute most to sales value.

## Dataset and attribution

- **Dataset:** Online Retail, UCI Machine Learning Repository
- **DOI:** [10.24432/C5BW33](https://doi.org/10.24432/C5BW33)
- **Original source:** Daqing Chen, *Online Retail* (2015)
- **Source records:** 541,909 transaction lines
- **Observed period:** 1 December 2010–9 December 2011
- **Currency:** GBP (£)

The source is historical transaction data for a UK-based online retailer. Results describe this sample and should not be read as current market performance.

## Tools and technologies

- Microsoft Power BI Desktop
- DAX measures and Power Query
- Python, pandas and SQLite in the companion analysis workflow
- SQL for reusable business questions
- GitHub Actions for reproducible analysis

## Data preparation and model

The companion pipeline validates the source workbook, removes duplicate transaction lines, and separates cancelled invoices and non-positive quantity or price lines from positive sales reporting. Customer IDs can be missing: those rows remain in overall sales reporting, while customer-specific measures only count identified IDs.

The Power BI report uses a single `sales` fact table. It includes invoice, product, date, quantity, unit price, customer, country and derived time fields. `InvoiceNo` is text so invoice identifiers retain their intended form. Revenue is calculated from quantity and unit price. The report uses year and country slicers on the Sales Overview page.

See [DATA_DICTIONARY.md](DATA_DICTIONARY.md) for field definitions and [INSIGHTS.md](INSIGHTS.md) for the analysis findings and caveats.

## KPI definitions

| KPI | Verified value | Definition |
|---|---:|---|
| Total Revenue GBP | **£10,642,110.80** | Sum of sales-line revenue in the report context |
| Total Orders | **19,960** | Distinct invoice numbers |
| Total Quantity Sold | **5,572,420** | Sum of transaction-line quantity |
| Unique Customers | **4,338** | Distinct nonblank customer IDs |
| Average Order Value | **£533.17** | Total Revenue GBP ÷ Total Orders |

These are sales measures for the supplied report context. They are not profit measures.

## Dashboard pages

### 1. Sales Overview
Five KPI cards, monthly revenue trend, revenue by country, and Year and Country slicers. Use this page to review overall sales and compare time periods or markets.

### 2. Product Performance
Revenue and quantity comparisons, a product detail table, and a revenue-ranked Top 10 product view. The blank product code is excluded from product-level visuals.

### 3. Customer & Order Insights
Unique customer and average order value cards, orders by weekday and hour, and a country/customer summary table. Use this page to explore order timing and geographic customer activity.

## Dashboard screenshots

### Sales Overview
![Sales Overview dashboard](powerbi/screenshots/sales-overview.jpg)

### Product Performance
![Product Performance dashboard](powerbi/screenshots/product-performance.jpg)

### Customer & Order Insights
![Customer and Order Insights dashboard](powerbi/screenshots/customer-order-insights.jpg)

## Key findings

- The United Kingdom contributes **£9,001,744.09**, approximately **84.6%** of the **£10,642,110.80** revenue total.
- **November 2011** is the highest-revenue month in the sample at **£1,503,866.78** across **2,769** invoices.
- The recorded order count peaks at **12:00** with **3,220** invoices.
- Thursday has the highest weekday revenue among recorded days. Saturday has no source rows, so it should not be interpreted as evidence of zero demand.
- The Top 10 product chart ranks ten nonblank product codes by revenue. High-value one-off orders can affect product rankings.

## Business recommendations

1. Prioritize UK performance monitoring because the sample is highly concentrated in that market; evaluate international markets separately.
2. Investigate the September–November rise in the observed period, but treat it as a historical pattern rather than a forecast or proof of campaign impact.
3. Pair product revenue with units and order frequency before making assortment decisions, especially for products with possible one-off bulk orders.
4. Use weekday and hour patterns to guide further staffing or promotion analysis, validating them against current operational data first.
5. Track returns and cancellations separately from sales revenue, and reconcile them with refund records before estimating their financial impact.

## Limitations and data caveats

- Data ends on 9 December 2011 and is not representative of current e-commerce behavior.
- Revenue is **not profit**; costs, margins, shipping, tax, marketing and operating expenses are not supplied.
- **135,080** source rows have no CustomerID. Customer-level measures cover identified customers only.
- Cancellation and return line values are not reconciled refund amounts.
- Hourly patterns use the source timestamps; the dataset does not provide a normalized global time zone.
- Findings are descriptive and do not establish causality or forecast future performance.

## Access the Power BI report

Download the [refined Power BI Desktop report](powerbi/ecommerce-sales-analytics-portfolio-final.pbix). Open it with Microsoft Power BI Desktop. The report is provided as a portfolio artifact; the UCI source workbook remains available from the [dataset record](https://doi.org/10.24432/C5BW33).

## Project files

- `dashboard/` — companion web dashboard
- `powerbi/` — DAX, Power Query and report documentation
- `powerbi/screenshots/` — refined report page screenshots
- `sql/` and `src/` — analysis queries and pipeline scripts
