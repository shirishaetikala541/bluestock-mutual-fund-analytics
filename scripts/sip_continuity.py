import pandas as pd
import os

print("=" * 60)
print("SIP Continuity Analysis")
print("=" * 60)

os.makedirs("reports", exist_ok=True)

df = pd.read_csv("data/processed/investor_transactions.csv")

df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Keep only SIP transactions
sip = df[df["transaction_type"].str.upper() == "SIP"].copy()

results = []

for investor, group in sip.groupby("investor_id"):

    group = group.sort_values("transaction_date")

    if len(group) < 6:
        continue

    gaps = group["transaction_date"].diff().dt.days.dropna()

    avg_gap = gaps.mean()

    status = "At-Risk" if avg_gap > 35 else "Active"

    results.append({
        "investor_id": investor,
        "sip_transactions": len(group),
        "average_gap_days": round(avg_gap, 2),
        "status": status
    })

report = pd.DataFrame(results)

report.to_csv(
    "reports/sip_continuity_report.csv",
    index=False
)

print(report.head(10))

print("\nTotal Investors Analysed:", len(report))
print("At-Risk Investors:", (report["status"] == "At-Risk").sum())

print("\nReport Saved")
print("reports/sip_continuity_report.csv")