import pandas as pd
import plotly.express as px
import os

print("=" * 60)
print("NAV Trend Analysis")
print("=" * 60)

# --------------------------------
# Create output folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load NAV data
# --------------------------------
nav = pd.read_csv("data/processed/nav_daily_returns.csv")

nav["date"] = pd.to_datetime(nav["date"])

# --------------------------------
# Load Fund Names
# --------------------------------
fund = pd.read_csv("data/processed/fund_master.csv")

nav = nav.merge(
    fund[["amfi_code", "scheme_name"]],
    on="amfi_code",
    how="left"
)

# --------------------------------
# Keep 2022-2026
# --------------------------------
nav = nav[
    (nav["date"] >= "2022-01-01") &
    (nav["date"] <= "2026-12-31")
]

# --------------------------------
# Interactive Plot
# --------------------------------
fig = px.line(
    nav,
    x="date",
    y="nav",
    color="scheme_name",
    title="Daily NAV Trend (2022–2026)"
)

# --------------------------------
# Bull Run Highlight
# --------------------------------
fig.add_vrect(
    x0="2023-01-01",
    x1="2023-12-31",
    fillcolor="green",
    opacity=0.08,
    annotation_text="2023 Bull Run",
    line_width=0
)

# --------------------------------
# Market Correction Highlight
# --------------------------------
fig.add_vrect(
    x0="2024-01-01",
    x1="2024-12-31",
    fillcolor="red",
    opacity=0.08,
    annotation_text="2024 Market Correction",
    line_width=0
)

fig.update_layout(
    template="plotly_white",
    height=700
)

# --------------------------------
# Save HTML
# --------------------------------
fig.write_html(
    "reports/charts/eda/nav_trend.html"
)

# --------------------------------
# Save PNG (requires kaleido)
# --------------------------------
try:
    fig.write_image(
        "reports/charts/eda/nav_trend.png",
        width=1400,
        height=700
    )
    print("PNG Saved")
except Exception:
    print("PNG not saved (Install kaleido if needed)")

print("HTML Saved")
print("reports/charts/eda/nav_trend.html")