import pandas as pd
import numpy as np
from scipy.stats import linregress

print("=" * 60)
print("Alpha & Beta Calculation")
print("=" * 60)

# -------------------------
# Fund Daily Returns
# -------------------------
fund = pd.read_csv("data/processed/nav_daily_returns.csv")
fund["date"] = pd.to_datetime(fund["date"])

# -------------------------
# Benchmark
# -------------------------
bench = pd.read_csv("data/processed/benchmark_indices.csv")
bench["date"] = pd.to_datetime(bench["date"])

# Use NIFTY100 only
bench = bench[bench["index_name"] == "NIFTY100"].copy()

bench = bench.sort_values("date")

bench["benchmark_return"] = bench["close_value"].pct_change()

results = []

for amfi_code, group in fund.groupby("amfi_code"):

    merged = group.merge(
        bench[["date", "benchmark_return"]],
        on="date",
        how="inner"
    )

    merged = merged.dropna()

    if len(merged) < 30:
        continue

    slope, intercept, r, p, stderr = linregress(
        merged["benchmark_return"],
        merged["daily_return"]
    )

    alpha = intercept * 252
    beta = slope

    results.append({
        "amfi_code": amfi_code,
        "alpha": alpha,
        "beta": beta,
        "r_squared": r**2
    })

result = pd.DataFrame(results)

fund_master = pd.read_csv("data/processed/fund_master.csv")

result = result.merge(
    fund_master[["amfi_code", "scheme_name"]],
    on="amfi_code"
)

result = result.sort_values(
    "alpha",
    ascending=False
)

result.to_csv(
    "reports/alpha_beta.csv",
    index=False
)

print(result.head())

print("\nSaved:")
print("reports/alpha_beta.csv")