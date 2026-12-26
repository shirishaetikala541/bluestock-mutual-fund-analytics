import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("Investor Demographics")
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
# Age Group Pie Chart
# --------------------------------
age = df["age_group"].value_counts()

plt.figure(figsize=(7,7))

plt.pie(
    age,
    labels=age.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Investor Age Group Distribution")

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/age_distribution.png",
    dpi=300
)

plt.close()

# --------------------------------
# Gender Distribution
# --------------------------------
gender = df["gender"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    gender,
    labels=gender.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Gender Distribution")

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/gender_distribution.png",
    dpi=300
)

plt.close()

# --------------------------------
# SIP Amount Box Plot
# --------------------------------
plt.figure(figsize=(10,6))

sns.boxplot(
    data=df,
    x="age_group",
    y="amount_inr"
)

plt.title("Investment Amount by Age Group")

plt.xlabel("Age Group")

plt.ylabel("Investment Amount (₹)")

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    "reports/charts/eda/sip_boxplot.png",
    dpi=300
)

plt.close()

print("Charts Saved Successfully")

print("reports/charts/eda/age_distribution.png")
print("reports/charts/eda/gender_distribution.png")
print("reports/charts/eda/sip_boxplot.png")