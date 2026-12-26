import pandas as pd

# Load data
df = pd.read_csv("data/raw/nav_history.csv")

print("=" * 50)
print("Cleaning NAV History")
print("=" * 50)

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Sort
df = df.sort_values(["amfi_code", "date"])

# Remove duplicate rows
duplicates = df.duplicated().sum()
df = df.drop_duplicates()

# Forward fill NAV within each AMFI code
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Keep only valid NAV values
invalid_nav = (df["nav"] <= 0).sum()
df = df[df["nav"] > 0]

# Save cleaned file
output_path = "data/processed/nav_history.csv"
df.to_csv(output_path, index=False)

print(f"Duplicates Removed : {duplicates}")
print(f"Invalid NAV Records Removed : {invalid_nav}")
print(f"Final Rows : {len(df)}")
print(f"Saved : {output_path}")