# Power BI dashboard specification

This is a build guide, not a completed Power BI report file.

## Data model

- Import `data/retail_orders.csv` as `retail_orders`.
- Set `order_date` to Date, `unit_price` to Decimal Number, and `discount_pct` to Decimal Number.
- Create a dedicated Date table, mark it as the date table, and relate it one-to-many to `retail_orders[order_date]`.
- Add the measures in `measures.dax`.

## Page 1 — Executive overview

- KPI cards: Net Sales, Orders, Average Order Value, Units Sold, Customers.
- Line chart: monthly Net Sales.
- Bar chart: Net Sales by Region.
- Slicers: Date, Region, Segment.

## Page 2 — Product performance

- Bar chart: Net Sales by Category and Product.
- Matrix: Category × Region with Net Sales and Units Sold.
- KPI: Discount Value.

## Page 3 — Customer behaviour

- KPI: Repeat Customer Rate.
- Bar chart: customers and Net Sales by Segment.
- Donut chart: payment-method order mix.

## Review checklist

- Confirm totals reconcile to the Python output tables.
- Use consistent INR formatting and readable labels.
- Avoid implying that this synthetic sample represents real customers or a real retailer.
- Add a visible note: “Illustrative synthetic dataset — not actual business performance.”
