import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/scheme_performance.csv")

print("=" * 60)
print("Cleaning Scheme Performance")
print("=" * 60)

# Numeric columns to validate
numeric_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "expense_ratio_pct"
]

# Convert to numeric
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Count missing values after conversion
print("\nMissing values after numeric conversion:")
print(df[numeric_cols].isnull().sum())

# Validate expense ratio
invalid_expense = df[
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
]

print("\nInvalid Expense Ratio Records :", len(invalid_expense))

# Save anomaly report
invalid_expense.to_csv(
    "reports/expense_ratio_anomalies.csv",
    index=False
)

# Keep only valid records
df = df[
    (df["expense_ratio_pct"] >= 0.1) &
    (df["expense_ratio_pct"] <= 2.5)
]

# Save cleaned dataset
output_path = "data/processed/scheme_performance.csv"
df.to_csv(output_path, index=False)

print("\nFinal Rows :", len(df))
print("Saved :", output_path)
print("Anomaly Report : reports/expense_ratio_anomalies.csv")