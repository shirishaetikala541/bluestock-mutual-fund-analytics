import pandas as pd
import numpy as np

print("=" * 60)
print("Sortino Ratio Calculation")
print("=" * 60)

RF = 0.065
DAILY_RF = RF / 252

df = pd.read_csv("data/processed/nav_daily_returns.csv")

results = []

for amfi_code, group in df.groupby("amfi_code"):

    returns = group["daily_return"].dropna()

    if len(returns) == 0:
        continue

    downside = returns[returns < 0]

    if len(downside) == 0:
        continue

    downside_std = downside.std()

    if downside_std == 0:
        continue

    sortino = (
        (returns.mean() - DAILY_RF)
        / downside_std
    ) * np.sqrt(252)

    results.append({
        "amfi_code": amfi_code,
        "sortino_ratio": sortino
    })

result = pd.DataFrame(results)

fund = pd.read_csv("data/processed/fund_master.csv")

result = result.merge(
    fund[["amfi_code", "scheme_name"]],
    on="amfi_code"
)

result = result.sort_values(
    "sortino_ratio",
    ascending=False
)

result.to_csv(
    "reports/sortino_ratio.csv",
    index=False
)

print(result.head())

print("\nSaved:")
print("reports/sortino_ratio.csv")