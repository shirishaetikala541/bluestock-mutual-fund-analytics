import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("AUM Growth Analysis")
print("=" * 60)

# --------------------------------
# Create output folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
aum = pd.read_csv("data/processed/aum_by_fund_house.csv")

aum["date"] = pd.to_datetime(aum["date"])
aum["year"] = aum["date"].dt.year

# --------------------------------
# Keep 2022-2025
# --------------------------------
aum = aum[
    (aum["year"] >= 2022) &
    (aum["year"] <= 2025)
]

# --------------------------------
# Aggregate AUM
# --------------------------------
aum_summary = (
    aum.groupby(["year", "fund_house"])["aum_lakh_crore"]
       .sum()
       .reset_index()
)

# --------------------------------
# Plot
# --------------------------------
plt.figure(figsize=(16,8))

sns.barplot(
    data=aum_summary,
    x="year",
    y="aum_lakh_crore",
    hue="fund_house"
)

plt.title("Fund House-wise AUM Growth (2022–2025)")
plt.xlabel("Year")
plt.ylabel("AUM")
plt.xticks(rotation=0)

plt.legend(
    title="Fund House",
    bbox_to_anchor=(1.02,1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/aum_growth.png",
    dpi=300
)

plt.close()

# --------------------------------
# Find Highest AUM
# --------------------------------
top = aum_summary.sort_values(
    "aum_lakh_crore",
    ascending=False
).head(10)

print(top)

print("\nSaved:")
print("reports/charts/eda/aum_growth.png")