import pandas as pd

print("=" * 60)
print("Maximum Drawdown Calculation")
print("=" * 60)

df = pd.read_csv("data/processed/nav_daily_returns.csv")
df["date"] = pd.to_datetime(df["date"])

results = []

for amfi_code, group in df.groupby("amfi_code"):

    group = group.sort_values("date").copy()

    # Running maximum NAV
    group["running_max"] = group["nav"].cummax()

    # Peak date
    group["peak_date"] = group["date"].where(
        group["nav"] == group["running_max"]
    ).ffill()

    # Drawdown
    group["drawdown"] = group["nav"] / group["running_max"] - 1

    # Worst drawdown row
    worst = group.loc[group["drawdown"].idxmin()]

    results.append({
        "amfi_code": amfi_code,
        "peak_date": worst["peak_date"],
        "trough_date": worst["date"],
        "max_drawdown": worst["drawdown"]
    })

result = pd.DataFrame(results)

fund = pd.read_csv("data/processed/fund_master.csv")

result = result.merge(
    fund[["amfi_code", "scheme_name"]],
    on="amfi_code"
)

# Arrange columns
result = result[
    [
        "amfi_code",
        "scheme_name",
        "peak_date",
        "trough_date",
        "max_drawdown"
    ]
]

# Sort by worst drawdown
result = result.sort_values("max_drawdown")

result.to_csv(
    "reports/maximum_drawdown.csv",
    index=False
)

print(result.head())

print("\nSaved:")
print("reports/maximum_drawdown.csv")