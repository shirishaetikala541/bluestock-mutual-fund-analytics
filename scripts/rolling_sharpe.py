import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

print("=" * 60)
print("Rolling 90-Day Sharpe Ratio")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/advanced", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/nav_daily_returns.csv")

df["date"] = pd.to_datetime(df["date"])

# --------------------------------
# Select First 5 Funds
# --------------------------------
funds = sorted(df["amfi_code"].unique())[:5]

plt.figure(figsize=(14, 7))

for fund in funds:

    temp = (
        df[df["amfi_code"] == fund]
        .sort_values("date")
        .copy()
    )

    rolling_mean = temp["daily_return"].rolling(90).mean()
    rolling_std = temp["daily_return"].rolling(90).std()

    sharpe = (rolling_mean / rolling_std) * np.sqrt(252)

    plt.plot(
        temp["date"],
        sharpe,
        label=str(fund)
    )

plt.title("Rolling 90-Day Sharpe Ratio")
plt.xlabel("Date")
plt.ylabel("Sharpe Ratio")

plt.legend(title="AMFI Code")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "reports/charts/advanced/rolling_sharpe_chart.png",
    dpi=300
)

plt.close()

print("Chart Saved")
print("reports/charts/advanced/rolling_sharpe_chart.png")