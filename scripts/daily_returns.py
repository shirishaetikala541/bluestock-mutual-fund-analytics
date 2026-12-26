import pandas as pd
import matplotlib.pyplot as plt

print("=" * 60)
print("Daily Return Calculation")
print("=" * 60)

# Load NAV history
df = pd.read_csv("data/processed/nav_history.csv")

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Sort values
df = df.sort_values(["amfi_code", "date"])

# Daily Return = NAV_t / NAV_(t-1) - 1
df["daily_return"] = (
    df.groupby("amfi_code")["nav"]
      .pct_change()
)

# Save result
df.to_csv("data/processed/nav_daily_returns.csv", index=False)

# Distribution statistics
print(df["daily_return"].describe())

# Plot histogram
plt.figure(figsize=(8,5))
df["daily_return"].dropna().hist(bins=50)

plt.title("Daily Return Distribution")
plt.xlabel("Daily Return")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("reports/charts/daily_return_distribution.png")

print("\nSaved:")
print("data/processed/nav_daily_returns.csv")
print("reports/charts/daily_return_distribution.png")