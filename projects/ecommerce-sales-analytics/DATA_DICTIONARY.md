# Data dictionary and semantic model

## Fact table: sales
Grain: one retained transaction line after duplicate removal, excluding cancellations and non-positive quantity/price rows.

| Column | Type | Meaning |
|---|---|---|
| InvoiceNo | Text | Invoice identifier; distinct count gives order count |
| StockCode | Text | Product code |
| Description | Text | Product description |
| Quantity | Whole number | Units sold; positive in this fact table |
| InvoiceDate | Date/time | Transaction timestamp as provided by UCI |
| UnitPrice | Decimal / GBP | Unit selling price |
| CustomerID | Whole number, nullable | Source customer identifier |
| Country | Text | Customer country |
| Revenue | Decimal / GBP | Quantity × UnitPrice; not profit |
| YearMonth | Text | Calendar month label YYYY-MM |
| Year | Whole number | Calendar year |
| Month | Whole number | Calendar month number |
| DayName | Text | Weekday name |
| Hour | Whole number | Hour in source timestamp |

## Supporting outputs
- `monthly_sales`: monthly revenue, distinct invoices and units.
- `country_performance`: revenue, distinct invoices and units by country.
- `top_products`: top 100 StockCode/Description combinations by revenue.
- `weekday_performance`, `hourly_performance`: time-of-week and time-of-day aggregates.
- `customer_rfm`: one row per identified customer with revenue, invoice frequency, last/first purchase, recency and exploratory segment.
- `returns_summary`: counts and gross line-value proxy for cancellation/return lines.
- `data_quality_summary.json`: source and transformation row counts, date coverage and headline totals.

## Recommended Power BI relationships
Keep `sales` as the fact table. Add a Date dimension with a one-to-many relationship to the date portion of `sales[InvoiceDate]`; mark it as the date table. Add Product and Country dimensions only if a star schema is required for report expansion. The current DAX measures assume the fact table is named `sales`.

## Important semantic rules
- Count orders with DISTINCTCOUNT(InvoiceNo), never row count.
- Customer metrics are limited to nonblank CustomerID values.
- Returns and cancellations are not included in positive-sales revenue. Their gross line value is a proxy, not reconciled refunds.
- Dataset has no product cost, so profit and margin cannot be calculated.
