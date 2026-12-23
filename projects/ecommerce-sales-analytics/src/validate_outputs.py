"""Post-pipeline quality gates for the generated retail analytics outputs."""
from pathlib import Path
import json
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"

def main():
    required = [
        "cleaned_sales.csv", "monthly_sales.csv", "country_performance.csv",
        "top_products.csv", "weekday_performance.csv", "hourly_performance.csv",
        "customer_rfm.csv", "returns_summary.csv", "data_quality_summary.json",
        "ecommerce_sales.db"
    ]
    missing = [name for name in required if not (OUT / name).exists()]
    assert not missing, f"Missing outputs: {missing}"
    summary = json.loads((OUT / "data_quality_summary.json").read_text())
    sales = pd.read_csv(OUT / "cleaned_sales.csv", dtype={"InvoiceNo": "string", "StockCode": "string"}, low_memory=False)
    monthly = pd.read_csv(OUT / "monthly_sales.csv")
    customers = pd.read_csv(OUT / "customer_rfm.csv")
    assert len(sales) == summary["sales_lines"], "Sales row count mismatch"
    assert sales["Revenue"].notna().all(), "Revenue contains nulls"
    assert (sales["Revenue"] > 0).all(), "Non-positive sales revenue present"
    assert (sales["Quantity"] > 0).all(), "Non-positive sales quantity present"
    assert sales["InvoiceNo"].nunique() == summary["unique_orders"], "Order count mismatch"
    assert round(sales["Revenue"].sum(), 2) == summary["gross_sales_gbp"], "Revenue total mismatch"
    assert round(monthly["Revenue"].sum(), 2) == summary["gross_sales_gbp"], "Monthly total mismatch"
    assert customers["CustomerID"].is_unique, "RFM must have one row per customer"
    assert customers["RecencyDays"].ge(0).all(), "Negative recency detected"
    with sqlite3.connect(OUT / "ecommerce_sales.db") as con:
        db_rows = con.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
        db_revenue = con.execute("SELECT ROUND(SUM(Revenue),2) FROM sales").fetchone()[0]
    assert db_rows == len(sales), "SQLite sales row count mismatch"
    assert round(db_revenue, 2) == summary["gross_sales_gbp"], "SQLite revenue mismatch"
    print("PASS: output files, sales definitions, monthly reconciliation, RFM uniqueness and SQLite reconciliation")
    print(f"PASS: {len(sales):,} sales lines | {summary['unique_orders']:,} orders | GBP {summary['gross_sales_gbp']:,.2f}")

if __name__ == "__main__":
    main()
