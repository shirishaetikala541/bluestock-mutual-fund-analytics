import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("Geographic Distribution Analysis")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/investor_transactions.csv")

# --------------------------------
# State-wise Investment
# --------------------------------
state_data = (
    df.groupby("state")["amount_inr"]
      .sum()
      .sort_values(ascending=True)
)

plt.figure(figsize=(12,8))

plt.barh(
    state_data.index,
    state_data.values
)

plt.title("Investment Amount by State")
plt.xlabel("Investment Amount (₹)")
plt.ylabel("State")

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/state_distribution.png",
    dpi=300
)

plt.close()

# --------------------------------
# T30 vs B30 Pie Chart
# --------------------------------
tier = df["city_tier"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    tier,
    labels=tier.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("T30 vs B30 City Distribution")

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/city_tier.png",
    dpi=300
)

plt.close()

print("\nCharts Saved Successfully")
print("reports/charts/eda/state_distribution.png")
print("reports/charts/eda/city_tier.png")