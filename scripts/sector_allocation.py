import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("Sector Allocation Analysis")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/portfolio_holdings.csv")

# --------------------------------
# Aggregate Sector Weights
# --------------------------------
sector = (
    df.groupby("sector")["weight_pct"]
      .sum()
      .sort_values(ascending=False)
)

# --------------------------------
# Donut Chart
# --------------------------------
plt.figure(figsize=(9,9))

plt.pie(
    sector,
    labels=sector.index,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.85
)

# Create donut hole
centre_circle = plt.Circle((0, 0), 0.70, fc="white")
plt.gca().add_artist(centre_circle)

plt.title("Sector Allocation Across Equity Funds")

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/sector_allocation.png",
    dpi=300
)

plt.close()

print("Donut Chart Saved")
print("reports/charts/eda/sector_allocation.png")

print("\nTop 10 Sectors")
print(sector.head(10))