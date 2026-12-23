# Power BI build checklist

- [ ] Run the Python pipeline and download its GitHub Actions artifact.
- [ ] Extract outputs and update the local path in transform.m.
- [ ] Confirm revenue, orders and customer totals against data_quality_summary.json.
- [ ] Add measures from measures.dax and format GBP values.
- [ ] Build Executive Overview, Product & Geography, Customer Behaviour pages.
- [ ] Add slicers and validate cross-filter interactions.
- [ ] Confirm orders use distinct InvoiceNo, not row count.
- [ ] Show customer coverage caveat on customer page.
- [ ] State clearly that sales revenue is not profit.
- [ ] Save as ecommerce-sales-analytics.pbix and export preview only after validation.
