import sqlite3
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"
CHARTS_DIR = PROJECT_ROOT / "reports" / "charts"

CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# Database Connection
conn = sqlite3.connect(DB_PATH)

print("=" * 60)
print("BLUESTOCK MUTUAL FUND - EDA")
print("=" * 60)
print("Database Connected Successfully")

# Load Tables
scheme = pd.read_sql("SELECT * FROM scheme_performance", conn)
fund = pd.read_sql("SELECT * FROM fund_master", conn)
aum = pd.read_sql("SELECT * FROM aum_by_fund_house", conn)
sip = pd.read_sql("SELECT * FROM monthly_sip_inflows", conn)
transactions = pd.read_sql("SELECT * FROM investor_transactions", conn)

print("\nDatasets Loaded Successfully")

print("Scheme :", scheme.shape)
print("Fund :", fund.shape)
print("AUM :", aum.shape)
print("SIP :", sip.shape)
print("Transactions :", transactions.shape)

# =====================================================
# Chart 1 - Top 10 Fund Houses by AUM
# =====================================================

latest = aum.sort_values("date").groupby("fund_house").tail(1)

latest = latest.sort_values(
    "aum_crore",
    ascending=False
)

top10 = latest.head(10)

plt.figure(figsize=(12,6))

plt.bar(
    top10["fund_house"],
    top10["aum_crore"]
)

plt.xticks(rotation=45, ha="right")

plt.title("Top 10 Fund Houses by AUM")

plt.ylabel("AUM (Crore)")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart1_top10_aum.png",
    dpi=300
)

plt.close()

print("✓ Chart 1 Saved")

# =====================================================
# Chart 2 - Top 10 Schemes by 5-Year Return
# =====================================================

top_returns = scheme.sort_values(
    "return_5yr_pct",
    ascending=False
).head(10)

plt.figure(figsize=(12,6))

plt.bar(
    top_returns["scheme_name"],
    top_returns["return_5yr_pct"]
)

plt.xticks(rotation=60, ha="right")

plt.ylabel("5-Year Return (%)")

plt.title("Top 10 Schemes by 5-Year Return")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart2_top5yr_return.png",
    dpi=300
)

plt.close()

print("✓ Chart 2 Saved")

# =====================================================
# Chart 3 - Top Fund Houses by Number of Schemes
# =====================================================

latest_aum = (
    aum.sort_values("date")
       .groupby("fund_house")
       .tail(1)
       .sort_values("num_schemes", ascending=False)
       .head(10)
)

plt.figure(figsize=(12,6))

plt.bar(
    latest_aum["fund_house"],
    latest_aum["num_schemes"]
)

plt.xticks(rotation=45, ha="right")

plt.ylabel("Number of Schemes")

plt.title("Top 10 Fund Houses by Number of Schemes")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart3_num_schemes.png",
    dpi=300
)

plt.close()

print("✓ Chart 3 Saved")

# =====================================================
# Chart 4 - Transaction Type Distribution
# =====================================================

transaction_counts = transactions["transaction_type"].value_counts()

plt.figure(figsize=(8,6))

plt.pie(
    transaction_counts,
    labels=transaction_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Transaction Type Distribution")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart4_transaction_type.png",
    dpi=300
)

plt.close()

print("✓ Chart 4 Saved")

# =====================================================
# Chart 5 - Gender Distribution
# =====================================================

gender = transactions["gender"].value_counts()

plt.figure(figsize=(8,6))

plt.bar(
    gender.index,
    gender.values
)

plt.title("Investor Gender Distribution")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart5_gender_distribution.png",
    dpi=300
)

plt.close()

print("✓ Chart 5 Saved")

# =====================================================
# Chart 6 - Age Group Distribution
# =====================================================

age = transactions["age_group"].value_counts().sort_index()

plt.figure(figsize=(10,6))

plt.bar(age.index.astype(str), age.values)

plt.title("Investor Age Group Distribution")
plt.xlabel("Age Group")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart6_age_group.png",
    dpi=300
)

plt.close()

print("✓ Chart 6 Saved")

# =====================================================
# Chart 7 - Payment Mode
# =====================================================

payment = transactions["payment_mode"].value_counts()

plt.figure(figsize=(10,6))

plt.bar(payment.index.astype(str), payment.values)

plt.xticks(rotation=30)

plt.title("Payment Mode Distribution")
plt.ylabel("Transactions")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart7_payment_mode.png",
    dpi=300
)

plt.close()

print("✓ Chart 7 Saved")

# =====================================================
# Chart 8 - Top Cities by Transactions
# =====================================================

top_cities = transactions["city"].value_counts().head(10)

plt.figure(figsize=(12,6))

plt.bar(top_cities.index, top_cities.values)

plt.xticks(rotation=45, ha="right")

plt.title("Top 10 Cities by Transactions")
plt.ylabel("Transactions")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart8_top_cities.png",
    dpi=300
)

plt.close()

print("✓ Chart 8 Saved")

# =====================================================
# Chart 9 - Top States
# =====================================================

top_states = transactions["state"].value_counts().head(10)

plt.figure(figsize=(12,6))

plt.bar(top_states.index, top_states.values)

plt.xticks(rotation=45, ha="right")

plt.title("Top 10 States by Transactions")
plt.ylabel("Transactions")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart9_top_states.png",
    dpi=300
)

plt.close()

print("✓ Chart 9 Saved")

# =====================================================
# Chart 10 - Risk Grade Distribution
# =====================================================

risk = scheme["risk_grade"].value_counts()

plt.figure(figsize=(8,6))

plt.bar(risk.index.astype(str), risk.values)

plt.title("Risk Grade Distribution")
plt.ylabel("Schemes")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart10_risk_grade.png",
    dpi=300
)

plt.close()

print("✓ Chart 10 Saved")

# =====================================================
# Chart 11 - Scheme Categories
# =====================================================

category = scheme["category"].value_counts()

plt.figure(figsize=(12,6))

plt.bar(category.index.astype(str), category.values)

plt.xticks(rotation=45, ha="right")

plt.title("Scheme Category Distribution")
plt.ylabel("Number of Schemes")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart11_category_distribution.png",
    dpi=300
)

plt.close()

print("✓ Chart 11 Saved")

# =====================================================
# Chart 12 - Fund House Distribution
# =====================================================

fund_house = scheme["fund_house"].value_counts().head(10)

plt.figure(figsize=(12,6))

plt.bar(fund_house.index, fund_house.values)

plt.xticks(rotation=45, ha="right")

plt.title("Top Fund Houses by Number of Schemes")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart12_fund_house_distribution.png",
    dpi=300
)

plt.close()

print("✓ Chart 12 Saved")

# =====================================================
# Chart 13 - Morningstar Ratings
# =====================================================

ratings = scheme["morningstar_rating"].value_counts().sort_index()

plt.figure(figsize=(8,6))

plt.bar(ratings.index.astype(str), ratings.values)

plt.title("Morningstar Rating Distribution")
plt.ylabel("Schemes")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart13_morningstar_rating.png",
    dpi=300
)

plt.close()

print("✓ Chart 13 Saved")

# =====================================================
# Chart 14 - KYC Status
# =====================================================

kyc = transactions["kyc_status"].value_counts()

plt.figure(figsize=(8,6))

plt.pie(
    kyc.values,
    labels=kyc.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("KYC Status Distribution")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart14_kyc_status.png",
    dpi=300
)

plt.close()

print("✓ Chart 14 Saved")

# =====================================================
# Chart 15 - City Tier Distribution
# =====================================================

tier = transactions["city_tier"].value_counts()

plt.figure(figsize=(8,6))

plt.bar(tier.index.astype(str), tier.values)

plt.title("City Tier Distribution")
plt.ylabel("Investors")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart15_city_tier.png",
    dpi=300
)

plt.close()

print("✓ Chart 15 Saved")