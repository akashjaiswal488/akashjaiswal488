"""Reproducible analysis of the UCI Online Retail transaction dataset."""
from pathlib import Path
import json
import sqlite3
import urllib.request
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "Online Retail.xlsx"
OUT = ROOT / "outputs"
DB = OUT / "ecommerce_sales.db"
DATA_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"

def download_data():
    RAW.parent.mkdir(parents=True, exist_ok=True)
    if not RAW.exists():
        print("Downloading official UCI Online Retail workbook...")
        urllib.request.urlretrieve(DATA_URL, RAW)

def main():
    download_data()
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_excel(RAW, sheet_name="Online Retail")
    df.columns = [str(c).strip().replace(" ", "") for c in df.columns]
    required = ["InvoiceNo","StockCode","Description","Quantity","InvoiceDate","UnitPrice","CustomerID","Country"]
    missing = sorted(set(required) - set(df.columns))
    if missing:
        raise ValueError(f"Unexpected source schema; missing columns: {missing}")
    df["InvoiceNo"] = df["InvoiceNo"].astype(str).str.strip()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    for c in ["Quantity","UnitPrice","CustomerID"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    source_rows = len(df)
    missing_customer_rows = int(df["CustomerID"].isna().sum())
    invalid_date_rows = int(df["InvoiceDate"].isna().sum())
    df = df.dropna(subset=["InvoiceNo","InvoiceDate","Quantity","UnitPrice"])
    df = df.drop_duplicates()
    cancelled = df["InvoiceNo"].str.upper().str.startswith("C")
    returns = df[(df["Quantity"] < 0) | cancelled].copy()
    returns["ReturnValue"] = (returns["Quantity"].abs() * returns["UnitPrice"]).clip(lower=0)
    sales = df[(~cancelled) & (df["Quantity"] > 0) & (df["UnitPrice"] > 0)].copy()
    sales["Revenue"] = sales["Quantity"] * sales["UnitPrice"]
    sales["InvoiceDate"] = pd.to_datetime(sales["InvoiceDate"])
    sales["YearMonth"] = sales["InvoiceDate"].dt.to_period("M").astype(str)
    sales["Year"] = sales["InvoiceDate"].dt.year
    sales["Month"] = sales["InvoiceDate"].dt.month
    sales["DayName"] = sales["InvoiceDate"].dt.day_name()
    sales["Hour"] = sales["InvoiceDate"].dt.hour
    sales["CustomerID"] = sales["CustomerID"].astype("Int64")
    identified = sales.dropna(subset=["CustomerID"]).copy()

    monthly = sales.groupby("YearMonth", as_index=False).agg(Revenue=("Revenue","sum"), Orders=("InvoiceNo","nunique"), Units=("Quantity","sum"))
    country = sales.groupby("Country", as_index=False).agg(Revenue=("Revenue","sum"), Orders=("InvoiceNo","nunique"), Units=("Quantity","sum")).sort_values("Revenue", ascending=False)
    product = sales.groupby(["StockCode","Description"], as_index=False).agg(Revenue=("Revenue","sum"), Units=("Quantity","sum"), Orders=("InvoiceNo","nunique")).sort_values("Revenue", ascending=False)
    daily = sales.groupby("DayName", as_index=False).agg(Revenue=("Revenue","sum"), Orders=("InvoiceNo","nunique"))
    hourly = sales.groupby("Hour", as_index=False).agg(Revenue=("Revenue","sum"), Orders=("InvoiceNo","nunique"))
    customer = identified.groupby("CustomerID", as_index=False).agg(Revenue=("Revenue","sum"), Orders=("InvoiceNo","nunique"), LastPurchase=("InvoiceDate","max"), FirstPurchase=("InvoiceDate","min"))
    snapshot = identified["InvoiceDate"].max() + pd.Timedelta(days=1)
    customer["RecencyDays"] = (snapshot - customer["LastPurchase"]).dt.days
    customer["Frequency"] = customer["Orders"]
    customer["Monetary"] = customer["Revenue"]
    customer["RFM_Segment"] = np.select(
        [customer["RecencyDays"] <= 30, customer["RecencyDays"] <= 90, customer["RecencyDays"] <= 180],
        ["Recent","Warm","At Risk"], default="Inactive"
    )
    returns_summary = pd.DataFrame([{
        "return_or_cancel_lines": len(returns),
        "return_or_cancel_value_gbp": float(returns["ReturnValue"].sum()),
        "negative_quantity_lines": int((df["Quantity"] < 0).sum()),
        "cancelled_invoice_lines": int(cancelled.sum())
    }])
    summary = {
        "source": "UCI Online Retail (Chen, 2015), DOI 10.24432/C5BW33",
        "source_rows": source_rows,
        "rows_after_basic_cleaning": len(df),
        "sales_lines": len(sales),
        "unique_orders": int(sales["InvoiceNo"].nunique()),
        "identified_customers": int(identified["CustomerID"].nunique()),
        "products": int(sales["StockCode"].nunique()),
        "countries": int(sales["Country"].nunique()),
        "gross_sales_gbp": round(float(sales["Revenue"].sum()), 2),
        "return_or_cancel_lines": len(returns),
        "return_or_cancel_value_gbp": round(float(returns["ReturnValue"].sum()), 2),
        "missing_customer_rows_in_source": missing_customer_rows,
        "invalid_date_rows_in_source": invalid_date_rows,
        "analysis_start": str(sales["InvoiceDate"].min()),
        "analysis_end": str(sales["InvoiceDate"].max()),
        "currency": "GBP",
        "note": "Revenue is positive-quantity, positive-price sales line value; not profit. Returns/cancellations are reported separately."
    }
    sales.to_csv(OUT / "cleaned_sales.csv", index=False)
    monthly.to_csv(OUT / "monthly_sales.csv", index=False)
    country.to_csv(OUT / "country_performance.csv", index=False)
    product.head(100).to_csv(OUT / "top_products.csv", index=False)
    daily.to_csv(OUT / "weekday_performance.csv", index=False)
    hourly.to_csv(OUT / "hourly_performance.csv", index=False)
    customer.to_csv(OUT / "customer_rfm.csv", index=False)
    returns_summary.to_csv(OUT / "returns_summary.csv", index=False)
    (OUT / "data_quality_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with sqlite3.connect(DB) as con:
        sales.to_sql("sales", con, if_exists="replace", index=False)
        monthly.to_sql("monthly_sales", con, if_exists="replace", index=False)
        country.to_sql("country_performance", con, if_exists="replace", index=False)
        customer.to_sql("customer_rfm", con, if_exists="replace", index=False)
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(12,5))
    ax.plot(monthly["YearMonth"], monthly["Revenue"], marker="o")
    ax.set(title="Monthly sales revenue", xlabel="Month", ylabel="Revenue (GBP)")
    ax.tick_params(axis="x", rotation=55); fig.tight_layout()
    fig.savefig(OUT / "monthly_revenue.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(10,6))
    top=country.head(10).sort_values("Revenue")
    ax.barh(top["Country"], top["Revenue"])
    ax.set(title="Top 10 countries by sales revenue", xlabel="Revenue (GBP)")
    fig.tight_layout(); fig.savefig(OUT / "country_revenue.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(10,6))
    top=product.head(10).sort_values("Revenue")
    ax.barh(top["Description"].fillna("Unknown"), top["Revenue"])
    ax.set(title="Top 10 products by sales revenue", xlabel="Revenue (GBP)")
    fig.tight_layout(); fig.savefig(OUT / "top_products.png", dpi=160); plt.close(fig)
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
