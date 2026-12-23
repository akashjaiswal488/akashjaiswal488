"""Data-quality review and exploratory analysis for IBM Telco churn."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "Telco-Customer-Churn.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def load_data() -> pd.DataFrame:
    if not RAW.exists():
        raise FileNotFoundError("Run: python src/download_data.py")
    df = pd.read_csv(RAW)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    return df

def main() -> None:
    df = load_data()
    required = {"customerID", "tenure", "MonthlyCharges", "TotalCharges", "Churn"}
    missing_columns = required - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    quality = pd.DataFrame({
        "missing_count": df.isna().sum(),
        "missing_pct": (df.isna().mean() * 100).round(2),
        "dtype": df.dtypes.astype(str),
    })
    quality.to_csv(OUT / "data_quality.csv")
    duplicate_ids = int(df["customerID"].duplicated().sum())
    churn_rate = df["Churn"].eq("Yes").mean() * 100
    print(f"Rows: {len(df):,}; columns: {df.shape[1]}")
    print(f"Duplicate customer IDs: {duplicate_ids}")
    print(f"Churn rate: {churn_rate:.2f}%")
    print("\nMissing values (non-zero):")
    print(quality.loc[quality["missing_count"] > 0].to_string())

    df["tenure_band"] = pd.cut(
        df["tenure"], bins=[-1, 12, 24, 48, 60, 72],
        labels=["0–12", "13–24", "25–48", "49–60", "61–72"]
    )
    summaries = {
        "churn_by_contract": df.groupby("Contract", observed=False)["Churn"].apply(lambda x: x.eq("Yes").mean()).mul(100).rename("churn_pct"),
        "churn_by_tenure_band": df.groupby("tenure_band", observed=False)["Churn"].apply(lambda x: x.eq("Yes").mean()).mul(100).rename("churn_pct"),
        "churn_by_payment": df.groupby("PaymentMethod", observed=False)["Churn"].apply(lambda x: x.eq("Yes").mean()).mul(100).rename("churn_pct"),
        "churn_by_internet": df.groupby("InternetService", observed=False)["Churn"].apply(lambda x: x.eq("Yes").mean()).mul(100).rename("churn_pct"),
    }
    for name, table in summaries.items():
        table.to_csv(OUT / f"{name}.csv")

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.countplot(data=df, x="Churn", ax=ax)
    ax.set_title("Customer churn distribution")
    ax.set_xlabel("Churn")
    ax.set_ylabel("Customers")
    fig.tight_layout()
    fig.savefig(OUT / "churn_distribution.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    sns.barplot(data=df, x="Contract", y=df["Churn"].eq("Yes").astype(int), ax=ax, errorbar=None)
    ax.set_title("Churn rate by contract type")
    ax.set_xlabel("Contract")
    ax.set_ylabel("Churn rate")
    ax.yaxis.set_major_formatter(lambda x, pos: f"{x:.0%}")
    fig.tight_layout()
    fig.savefig(OUT / "churn_by_contract.png", dpi=160)
    plt.close(fig)

    print(f"\nEDA outputs saved to {OUT}")

if __name__ == "__main__":
    main()
