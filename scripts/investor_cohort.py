import pandas as pd
import os

print("=" * 60)
print("Investor Cohort Analysis")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/investor_transactions.csv")

df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# --------------------------------
# First Transaction Year (Cohort)
# --------------------------------
first_year = (
    df.groupby("investor_id")["transaction_date"]
      .min()
      .dt.year
      .reset_index()
      .rename(columns={"transaction_date": "cohort_year"})
)

df = df.merge(first_year, on="investor_id")

# --------------------------------
# Average SIP Amount
# --------------------------------
avg_amount = (
    df.groupby("cohort_year")["amount_inr"]
      .mean()
      .round(2)
)

# --------------------------------
# Total Investment
# --------------------------------
total_amount = (
    df.groupby("cohort_year")["amount_inr"]
      .sum()
      .round(2)
)

# --------------------------------
# Top Fund Preference
# --------------------------------
top_fund = (
    df.groupby(["cohort_year", "amfi_code"])
      .size()
      .reset_index(name="count")
      .sort_values(
          ["cohort_year", "count"],
          ascending=[True, False]
      )
      .drop_duplicates("cohort_year")
)

# --------------------------------
# Final Report
# --------------------------------
report = pd.DataFrame({
    "Average_Investment": avg_amount,
    "Total_Investment": total_amount
}).reset_index()

report = report.merge(
    top_fund[["cohort_year", "amfi_code"]],
    on="cohort_year"
)

report = report.rename(columns={"amfi_code": "Top_Fund"})


report.to_csv(
    "reports/investor_cohort_report.csv",
    index=False
)

print(report)

print("\nReport Saved")
print("reports/investor_cohort_report.csv")