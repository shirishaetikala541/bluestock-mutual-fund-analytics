import pandas as pd

print("=" * 60)
print("Simple Mutual Fund Recommender")
print("=" * 60)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/scheme_performance.csv")

# --------------------------------
# User Input
# --------------------------------
risk = input("Enter Risk Appetite (Low/Moderate/High): ").strip().title()

# --------------------------------
# Map Risk
# --------------------------------
if risk == "Low":
    grades = ["Low"]

elif risk == "Moderate":
    grades = ["Moderate"]

elif risk == "High":
    grades = ["High", "Very High"]

else:
    print("Invalid Risk Level")
    exit()

# --------------------------------
# Filter Funds
# --------------------------------
recommend = df[df["risk_grade"].isin(grades)].copy()

recommend = recommend.sort_values(
    by="sharpe_ratio",
    ascending=False
).head(3)

# --------------------------------
# Display
# --------------------------------
print("\nTop 3 Recommended Funds\n")

print(
    recommend[
        [
            "scheme_name",
            "fund_house",
            "risk_grade",
            "sharpe_ratio",
            "return_3yr_pct"
        ]
    ]
)

print("\nRecommendation Complete")