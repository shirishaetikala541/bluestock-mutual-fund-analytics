import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("=" * 60)
print("Benchmark Comparison")
print("=" * 60)

# ==========================================
# Load NAV Data
# ==========================================
nav = pd.read_csv("data/processed/nav_daily_returns.csv")
nav["date"] = pd.to_datetime(nav["date"])

# Load Fund Names
fund_master = pd.read_csv("data/processed/fund_master.csv")

nav = nav.merge(
    fund_master[["amfi_code", "scheme_name"]],
    on="amfi_code",
    how="left"
)

# ==========================================
# Load Benchmark
# ==========================================
benchmark = pd.read_csv("data/processed/benchmark_indices.csv")
benchmark["date"] = pd.to_datetime(benchmark["date"])

# ==========================================
# Load Scorecard
# ==========================================
scorecard = pd.read_csv("reports/fund_scorecard.csv")

top5 = scorecard.nsmallest(
    5,
    "overall_rank"
)["amfi_code"].tolist()

# ==========================================
# Last 3 Years Only
# ==========================================
last_date = nav["date"].max()
start_date = last_date - pd.DateOffset(years=3)

nav = nav[nav["date"] >= start_date]
benchmark = benchmark[benchmark["date"] >= start_date]

# ==========================================
# Benchmark Returns
# ==========================================
benchmark = benchmark.sort_values(
    ["index_name", "date"]
)

benchmark["benchmark_return"] = (
    benchmark.groupby("index_name")["close_value"]
    .pct_change()
)

# ==========================================
# Plot
# ==========================================
plt.figure(figsize=(15, 8))

tracking_results = []

# ==========================================
# Plot Top 5 Funds
# ==========================================
for code in top5:

    fund = nav[
        nav["amfi_code"] == code
    ].copy()

    if fund.empty:
        continue

    fund = fund.sort_values("date")

    base = fund.iloc[0]["nav"]

    fund["growth"] = (
        fund["nav"] / base
    ) * 100

    plt.plot(
        fund["date"],
        fund["growth"],
        linewidth=2,
        label=fund.iloc[0]["scheme_name"][:30]
    )

    # Tracking Error vs NIFTY100
    benchmark100 = benchmark[
        benchmark["index_name"] == "NIFTY100"
    ][
        ["date", "benchmark_return"]
    ]

    merged = fund.merge(
        benchmark100,
        on="date",
        how="inner"
    )

    merged = merged.dropna()

    if len(merged) > 1:

        tracking_error = (
            (
                merged["daily_return"] -
                merged["benchmark_return"]
            ).std()
        ) * np.sqrt(252)

    else:

        tracking_error = np.nan

    tracking_results.append({

        "amfi_code": code,

        "scheme_name": fund.iloc[0]["scheme_name"],

        "tracking_error": tracking_error

    })

# ==========================================
# Plot Benchmarks
# ==========================================
for idx in ["NIFTY50", "NIFTY100"]:

    temp = benchmark[
        benchmark["index_name"] == idx
    ].copy()

    if temp.empty:
        continue

    temp = temp.sort_values("date")

    base = temp.iloc[0]["close_value"]

    temp["growth"] = (
        temp["close_value"] / base
    ) * 100

    plt.plot(
        temp["date"],
        temp["growth"],
        linestyle="--",
        linewidth=3,
        label=idx
    )

# ==========================================
# Chart Formatting
# ==========================================
plt.title(
    "Top 5 Funds vs NIFTY50 & NIFTY100 (Last 3 Years)"
)

plt.xlabel("Date")

plt.ylabel("Growth (Base = 100)")

plt.grid(True)

plt.legend()

plt.tight_layout()

# ==========================================
# Save Chart
# ==========================================
plt.savefig(
    "reports/charts/benchmark_comparison.png",
    dpi=300
)

# ==========================================
# Save Tracking Error
# ==========================================
tracking = pd.DataFrame(
    tracking_results
)

tracking.to_csv(
    "reports/tracking_error.csv",
    index=False
)

print("\nTracking Error")

print(tracking)

print("\nSaved Successfully")

print("reports/charts/benchmark_comparison.png")

print("reports/tracking_error.csv")