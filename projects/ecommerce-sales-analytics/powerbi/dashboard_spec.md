# Power BI report design — Retail Performance

Design: premium dark navy canvas, mint accent, 16:9 layout. Use GBP formatting and clear metric definitions.

## Page 1 — Executive overview
- KPI cards: Total Revenue (GBP), Orders, Average Order Value (GBP), Units Sold, Identified Customers.
- Monthly revenue line chart with order count tooltip.
- Revenue by country bar chart.
- Slicers: YearMonth, Country, DayName.

## Page 2 — Product and geography
- Top 10 products by revenue.
- Top 10 countries by revenue, with a separate international view excluding UK.
- Revenue and units by product.
- Country × month matrix with conditional formatting.
- Add a visible note that revenue is not profit.

## Page 3 — Customer behaviour
- Identified customers, repeat customer rate and revenue per identified customer.
- Customer RFM segment distribution.
- Recency vs monetary scatter plot.
- Revenue contribution by RFM segment.
- Include a data-coverage note: rows without CustomerID remain in sales totals but are excluded from customer analysis.

## Data and validation
- Load `outputs/cleaned_sales.csv` as table `sales` using `transform.m`.
- Add measures from `measures.dax`.
- Compare Power BI totals against `outputs/data_quality_summary.json`.
- Use invoice-level distinct count for orders; never count line items as orders.
- Do not infer profit, margin, marketing ROI or current trends from this dataset.
- Treat return/cancellation reporting separately from positive sales revenue.
