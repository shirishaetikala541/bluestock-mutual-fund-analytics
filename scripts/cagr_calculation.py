import pandas as pd

print("=" * 60)
print("CAGR Calculation (1Y, 3Y, 5Y)")
print("=" * 60)

# Load NAV data
df = pd.read_csv("data/processed/nav_daily_returns.csv")
df["date"] = pd.to_datetime(df["date"])

# Load fund details
fund = pd.read_csv("data/processed/fund_master.csv")


def calculate_cagr(group, years):
    last_date = group["date"].max()
    start_date = last_date - pd.DateOffset(years=years)

    temp = group[group["date"] >= start_date].copy()

    if len(temp) < 2:
        return None

    nav_start = temp.iloc[0]["nav"]
    nav_end = temp.iloc[-1]["nav"]

    if nav_start <= 0:
        return None

    cagr = (nav_end / nav_start) ** (1 / years) - 1
    return cagr


results = []

for amfi_code, group in df.groupby("amfi_code"):
    group = group.sort_values("date")

    results.append({
        "amfi_code": amfi_code,
        "cagr_1yr": calculate_cagr(group, 1),
        "cagr_3yr": calculate_cagr(group, 3),
        "cagr_5yr": calculate_cagr(group, 5)
    })

result = pd.DataFrame(results)

result = result.merge(
    fund[["amfi_code", "scheme_name"]],
    on="amfi_code"
)

result = result.sort_values(
    "cagr_3yr",
    ascending=False
)

result.to_csv(
    "reports/cagr_comparison.csv",
    index=False
)

print(result.head())
print("\nSaved : reports/cagr_comparison.csv")