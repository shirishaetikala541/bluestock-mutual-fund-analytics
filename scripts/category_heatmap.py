import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("Category Inflow Heatmap")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/category_inflows.csv")

df["month"] = pd.to_datetime(df["month"])

df["month_name"] = df["month"].dt.strftime("%b-%Y")

# --------------------------------
# Pivot Table
# --------------------------------
heatmap_data = df.pivot(
    index="category",
    columns="month_name",
    values="net_inflow_crore"
)

# --------------------------------
# Plot
# --------------------------------
plt.figure(figsize=(16,8))

sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".0f",
    cmap="YlGnBu",
    linewidths=0.5
)

plt.title("Category-wise Net Inflows Heatmap")
plt.xlabel("Month")
plt.ylabel("Fund Category")

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/category_heatmap.png",
    dpi=300
)

plt.close()

print("Heatmap Saved")
print("reports/charts/eda/category_heatmap.png")