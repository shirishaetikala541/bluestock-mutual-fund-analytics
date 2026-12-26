import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("Sector HHI Concentration Analysis")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/advanced", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/portfolio_holdings.csv")

# Convert weight to fraction
df["weight_fraction"] = df["weight_pct"] / 100

# --------------------------------
# Calculate HHI
# --------------------------------
hhi = (
    df.groupby("amfi_code")["weight_fraction"]
      .apply(lambda x: (x ** 2).sum())
      .reset_index(name="HHI")
)

print("\nTop 10 Most Concentrated Funds")
print(hhi.sort_values("HHI", ascending=False).head(10))

# --------------------------------
# Plot
# --------------------------------
plt.figure(figsize=(10,6))

plt.hist(hhi["HHI"], bins=10)

plt.title("Distribution of Portfolio Concentration (HHI)")
plt.xlabel("HHI")
plt.ylabel("Number of Funds")

plt.tight_layout()

plt.savefig(
    "reports/charts/advanced/hhi_distribution.png",
    dpi=300
)

plt.close()

print("\nChart Saved")
print("reports/charts/advanced/hhi_distribution.png")