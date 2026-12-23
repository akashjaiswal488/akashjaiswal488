"""Reproducible analysis for the synthetic retail sales case study."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "retail_orders.csv"
df = pd.read_csv(DATA, parse_dates=["order_date"])
df["gross_sales"] = df["quantity"] * df["unit_price"]
df["discount_amount"] = df["gross_sales"] * df["discount_pct"]
df["net_sales"] = df["gross_sales"] - df["discount_amount"]
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

print("\nBUSINESS KPI SUMMARY")
print(f"Orders: {df['order_id'].nunique():,}")
print(f"Customers: {df['customer_id'].nunique():,}")
print(f"Net sales: ₹{df['net_sales'].sum():,.2f}")
print(f"Average order value: ₹{df.groupby('order_id')['net_sales'].sum().mean():,.2f}")
print(f"Units sold: {df['quantity'].sum():,}")
print("\nMONTHLY SALES")
print(df.groupby("order_month")["net_sales"].sum().round(2).to_string())
print("\nSALES BY REGION")
print(df.groupby("region")["net_sales"].sum().sort_values(ascending=False).round(2).to_string())
print("\nSALES BY CATEGORY")
print(df.groupby("category")["net_sales"].sum().sort_values(ascending=False).round(2).to_string())
print("\nSEGMENT PERFORMANCE")
print(df.groupby("segment").agg(orders=("order_id","nunique"),customers=("customer_id","nunique"),net_sales=("net_sales","sum")).round(2).to_string())
print("\nPAYMENT MIX")
print(df.groupby("payment_method")["order_id"].nunique().sort_values(ascending=False).to_string())
