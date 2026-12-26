import pandas as pd
import numpy as np

print("=" * 60)
print("Sharpe Ratio Calculation")
print("=" * 60)

RF = 0.065      # 6.5% annual risk-free rate
DAILY_RF = RF / 252

df = pd.read_csv("data/processed/nav_daily_returns.csv")

results = []

for amfi_code, group in df.groupby("amfi_code"):

    returns = group["daily_return"].dropna()

    if len(returns) == 0:
        continue

    sharpe = (
        (returns.mean() - DAILY_RF)
        / returns.std()
    ) * np.sqrt(252)

    results.append({
        "amfi_code": amfi_code,
        "sharpe_ratio": sharpe
    })

result = pd.DataFrame(results)

fund = pd.read_csv("data/processed/fund_master.csv")

result = result.merge(
    fund[["amfi_code", "scheme_name"]],
    on="amfi_code"
)

result = result.sort_values(
    "sharpe_ratio",
    ascending=False
)

result.to_csv(
    "reports/sharpe_ratio.csv",
    index=False
)

print(result.head())

print("\nSaved:")
print("reports/sharpe_ratio.csv")