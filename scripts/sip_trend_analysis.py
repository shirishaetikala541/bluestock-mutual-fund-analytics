import pandas as pd
import plotly.express as px
import os

print("=" * 60)
print("SIP Trend Analysis")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
sip = pd.read_csv("data/processed/monthly_sip_inflows.csv")

sip["month"] = pd.to_datetime(sip["month"])

# --------------------------------
# Plot
# --------------------------------
fig = px.line(
    sip,
    x="month",
    y="sip_inflow_crore",
    markers=True,
    title="Monthly SIP Inflows (2022–2025)"
)

# --------------------------------
# Highest SIP Inflow
# --------------------------------
max_row = sip.loc[sip["sip_inflow_crore"].idxmax()]

fig.add_annotation(
    x=max_row["month"],
    y=max_row["sip_inflow_crore"],
    text=f'Highest: ₹{max_row["sip_inflow_crore"]:,} Cr',
    showarrow=True,
    arrowhead=2
)

fig.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="SIP Inflow (₹ Crore)",
    height=650
)

# --------------------------------
# Save
# --------------------------------
fig.write_html(
    "reports/charts/eda/sip_trend.html"
)

try:
    fig.write_image(
        "reports/charts/eda/sip_trend.png",
        width=1400,
        height=700
    )
    print("PNG Saved")
except Exception:
    print("PNG not saved")

print("HTML Saved")
print("reports/charts/eda/sip_trend.html")

print("\nHighest SIP Inflow")
print(max_row)