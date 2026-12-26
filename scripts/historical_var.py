import pandas as pd
import os

print("=" * 60)
print("Historical VaR & CVaR Analysis")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/nav_daily_returns.csv")

# Remove missing daily returns
df = df.dropna(subset=["daily_return"])

results = []

# --------------------------------
# Calculate VaR & CVaR
# --------------------------------
for fund in sorted(df["amfi_code"].unique()):

    returns = df[df["amfi_code"] == fund]["daily_return"]

    if len(returns) < 30:
        continue

    # Historical 95% VaR (5th percentile)
    var95 = returns.quantile(0.05)

    # Conditional VaR (Expected Shortfall)
    cvar95 = returns[returns <= var95].mean()

    results.append({
        "amfi_code": fund,
        "observations": len(returns),
        "VaR_95": round(var95, 6),
        "CVaR_95": round(cvar95, 6)
    })

# --------------------------------
# Save Report
# --------------------------------
report = pd.DataFrame(results)

report = report.sort_values(
    by="VaR_95",
    ascending=True
)

report.to_csv(
    "reports/var_cvar_report.csv",
    index=False
)

print("\nTop 10 Highest Risk Funds")
print(report.head(10))

print("\nReport Saved")
print("reports/var_cvar_report.csv")