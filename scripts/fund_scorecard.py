import pandas as pd

print("=" * 60)
print("Fund Scorecard Calculation")
print("=" * 60)

# ===========================
# Load Data
# ===========================

performance = pd.read_csv("data/processed/scheme_performance.csv")
sharpe = pd.read_csv("reports/sharpe_ratio.csv")
alpha = pd.read_csv("reports/alpha_beta.csv")
drawdown = pd.read_csv("reports/maximum_drawdown.csv")

# ===========================
# Keep Required Columns
# ===========================

performance = performance[
    [
        "amfi_code",
        "scheme_name",
        "return_3yr_pct",
        "expense_ratio_pct"
    ]
]

sharpe = sharpe[
    [
        "amfi_code",
        "sharpe_ratio"
    ]
]

alpha = alpha[
    [
        "amfi_code",
        "alpha"
    ]
]

drawdown = drawdown[
    [
        "amfi_code",
        "max_drawdown"
    ]
]

# ===========================
# Merge
# ===========================

df = performance.merge(sharpe, on="amfi_code")
df = df.merge(alpha, on="amfi_code")
df = df.merge(drawdown, on="amfi_code")

# ===========================
# Ranking
# ===========================

df["return_rank"] = df["return_3yr_pct"].rank(
    ascending=False,
    method="dense"
)

df["sharpe_rank"] = df["sharpe_ratio"].rank(
    ascending=False,
    method="dense"
)

df["alpha_rank"] = df["alpha"].rank(
    ascending=False,
    method="dense"
)

# Lower expense ratio is better
df["expense_rank"] = df["expense_ratio_pct"].rank(
    ascending=True,
    method="dense"
)

# Smaller drawdown (less negative) is better
df["drawdown_rank"] = df["max_drawdown"].rank(
    ascending=False,
    method="dense"
)

# ===========================
# Weighted Score
# ===========================

max_rank = len(df)

df["score"] = (
    ((max_rank - df["return_rank"] + 1) / max_rank) * 30 +
    ((max_rank - df["sharpe_rank"] + 1) / max_rank) * 25 +
    ((max_rank - df["alpha_rank"] + 1) / max_rank) * 20 +
    ((max_rank - df["expense_rank"] + 1) / max_rank) * 15 +
    ((max_rank - df["drawdown_rank"] + 1) / max_rank) * 10
)

# ===========================
# Overall Rank
# ===========================

df["overall_rank"] = df["score"].rank(
    ascending=False,
    method="dense"
)

df = df.sort_values(
    "overall_rank"
)

# ===========================
# Save
# ===========================

df.to_csv(
    "reports/fund_scorecard.csv",
    index=False
)

print(df[
    [
        "overall_rank",
        "scheme_name",
        "score"
    ]
].head(10))

print("\nSaved : reports/fund_scorecard.csv")