import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "sales_data.csv"
OUT_DIR = BASE_DIR / "analytics" / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(CSV_PATH)
df["order_date"] = pd.to_datetime(df["order_date"])
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
df["sales"] = pd.to_numeric(df["sales"], errors="coerce").fillna(0.0)

sales_arr = df["sales"].to_numpy(dtype=float)
qty_arr = df["quantity"].to_numpy(dtype=float)

p25, p50, p75 = np.percentile(sales_arr, [25, 50, 75]) if len(sales_arr) else (0.0, 0.0, 0.0)
unit_price_arr = np.divide(sales_arr, qty_arr, out=np.zeros_like(sales_arr), where=qty_arr > 0)

summary = {
    "total_orders": int(len(df)),
    "total_quantity": int(np.sum(qty_arr)),
    "total_revenue": float(np.sum(sales_arr)),
    "avg_order_value": float(np.mean(sales_arr)) if len(sales_arr) else 0.0,
    "std_order_value": float(np.std(sales_arr)) if len(sales_arr) else 0.0,
    "p25_sales": float(p25),
    "median_sales": float(p50),
    "p75_sales": float(p75),
    "iqr_sales": float(p75 - p25),
    "avg_unit_price": float(np.mean(unit_price_arr)) if len(unit_price_arr) else 0.0,
}

(OUT_DIR / "summary_kpis.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

for col, fname, title in [
    ("region", "region_sales.png", "InsightIQ - Sales by Region"),
    ("category", "category_sales.png", "InsightIQ - Sales by Category"),
]:
    if col in df.columns:
        grp = df.groupby(col, as_index=False)["sales"].sum().sort_values("sales", ascending=False)
        plt.figure(figsize=(8, 4.5))
        plt.bar(grp[col].astype(str), grp["sales"])
        plt.title(title)
        plt.xlabel(col.capitalize())
        plt.ylabel("Revenue")
        plt.tight_layout()
        plt.savefig(OUT_DIR / fname, dpi=150)
        plt.close()
grp_trend = (
    df.groupby(df["order_date"].dt.to_period("M").astype(str), as_index=False)["sales"]
    .sum()
    .sort_values("order_date")
)
plt.figure(figsize=(8, 4.5))
plt.plot(grp_trend["order_date"], grp_trend["sales"], marker="o")
plt.title("InsightIQ - Sales Trend")
plt.xlabel("Period")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(OUT_DIR / "trend_sales.png", dpi=150)
plt.close()
print("Saved:", OUT_DIR / "summary_kpis.json")