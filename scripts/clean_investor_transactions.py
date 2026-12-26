import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/investor_transactions.csv")

print("=" * 50)
print("Cleaning Investor Transactions")
print("=" * 50)

# Convert date
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Standardize transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .str.strip()
    .str.title()
)

# Keep only valid transaction types
valid_types = ["Sip", "Lumpsum", "Redemption"]
df = df[df["transaction_type"].isin(valid_types)]

# Remove invalid amounts
invalid_amount = (df["amount_inr"] <= 0).sum()
df = df[df["amount_inr"] > 0]

# Check KYC status
print("\nKYC Status Values:")
print(df["kyc_status"].value_counts())

# Save cleaned dataset
output_path = "data/processed/investor_transactions.csv"
df.to_csv(output_path, index=False)

print("\nInvalid Amount Records Removed :", invalid_amount)
print("Final Rows :", len(df))
print("Saved :", output_path)