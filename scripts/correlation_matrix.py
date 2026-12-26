import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("NAV Return Correlation Matrix")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/nav_daily_returns.csv")

df["date"] = pd.to_datetime(df["date"])

# --------------------------------
# Select First 10 Funds
# --------------------------------
funds = df["amfi_code"].unique()[:10]

df = df[df["amfi_code"].isin(funds)]

# --------------------------------
# Pivot Daily Returns
# --------------------------------
pivot = df.pivot_table(
    index="date",
    columns="amfi_code",
    values="daily_return"
)

# --------------------------------
# Correlation Matrix
# --------------------------------
corr = pivot.corr()

# --------------------------------
# Plot
# --------------------------------
plt.figure(figsize=(10,8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    center=0,
    linewidths=0.5,
    fmt=".2f"
)

plt.title("Correlation Matrix of Daily Returns (10 Funds)")

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/correlation_matrix.png",
    dpi=300
)

plt.close()

print("Correlation Matrix Saved")
print("reports/charts/eda/correlation_matrix.png")