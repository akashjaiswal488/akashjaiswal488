"""Reproducible analysis for the synthetic retail sales case study."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "retail_orders.csv"
OUTPUT = ROOT / "outputs"
OUTPUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])

# Basic data-quality checks: fail early rather than silently analyse bad rows.
required = ["order_id", "order_date", "customer_id", "quantity", "unit_price", "discount_pct"]
missing = df[required].isna().sum()
assert not missing.any(), f"Missing required values:\n{missing[missing > 0]}"
assert df["order_id"].is_unique, "Expected one row per order in this line-item dataset."
assert (df["quantity"] > 0).all(), "Quantity must be positive."
assert (df["unit_price"] >= 0).all(), "Unit price cannot be negative."
assert df["discount_pct"].between(0, 1).all(), "Discount must be between 0 and 1."

df["gross_sales"] = df["quantity"] * df["unit_price"]
df["discount_amount"] = df["gross_sales"] * df["discount_pct"]
df["net_sales"] = df["gross_sales"] - df["discount_amount"]
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

monthly = df.groupby("order_month", as_index=False)["net_sales"].sum()
regional = df.groupby("region", as_index=False)["net_sales"].sum().sort_values("net_sales", ascending=False)
category = df.groupby("category", as_index=False)["net_sales"].sum().sort_values("net_sales", ascending=False)
segment = df.groupby("segment").agg(
    orders=("order_id", "nunique"),
    customers=("customer_id", "nunique"),
    net_sales=("net_sales", "sum"),
)

print("\nBUSINESS KPI SUMMARY")
print(f"Orders: {df['order_id'].nunique():,}")
print(f"Customers: {df['customer_id'].nunique():,}")
print(f"Net sales: ₹{df['net_sales'].sum():,.2f}")
print(f"Average order value: ₹{df.groupby('order_id')['net_sales'].sum().mean():,.2f}")
print(f"Units sold: {df['quantity'].sum():,}")
print("\nMONTHLY SALES")
print(monthly.to_string(index=False))
print("\nSALES BY REGION")
print(regional.round(2).to_string(index=False))
print("\nSALES BY CATEGORY")
print(category.round(2).to_string(index=False))
print("\nSEGMENT PERFORMANCE")
print(segment.round(2).to_string())

# Export dashboard-ready tables.
monthly.to_csv(OUTPUT / "monthly_sales.csv", index=False)
regional.to_csv(OUTPUT / "regional_sales.csv", index=False)
category.to_csv(OUTPUT / "category_sales.csv", index=False)
segment.to_csv(OUTPUT / "segment_performance.csv")

# Export simple, reproducible charts for a dashboard or report.
for frame, x, filename, title in [
    (monthly, "order_month", "monthly_sales.png", "Monthly net sales"),
    (regional, "region", "regional_sales.png", "Net sales by region"),
    (category, "category", "category_sales.png", "Net sales by category"),
]:
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.bar(frame[x], frame["net_sales"])
    ax.set_title(title)
    ax.set_ylabel("Net sales (INR)")
    ax.tick_params(axis="x", rotation=25)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUTPUT / filename, dpi=160)
    plt.close(fig)

print(f"\nAnalysis complete. Tables and charts saved to: {OUTPUT}")
