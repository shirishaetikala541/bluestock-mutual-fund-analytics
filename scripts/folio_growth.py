import pandas as pd
import plotly.express as px
import os

print("=" * 60)
print("Folio Growth Analysis")
print("=" * 60)

# --------------------------------
# Create Output Folder
# --------------------------------
os.makedirs("reports/charts/eda", exist_ok=True)

# --------------------------------
# Load Data
# --------------------------------
df = pd.read_csv("data/processed/industry_folio_count.csv")

df["month"] = pd.to_datetime(df["month"])

# --------------------------------
# Plot
# --------------------------------
fig = px.line(
    df,
    x="month",
    y="total_folios_crore",
    markers=True,
    title="Industry Folio Growth (2022–2025)"
)

# --------------------------------
# Start Annotation
# --------------------------------
start = df.iloc[0]

fig.add_annotation(
    x=start["month"],
    y=start["total_folios_crore"],
    text=f'Start: {start["total_folios_crore"]:.2f} Cr',
    showarrow=True,
    arrowhead=2
)

# --------------------------------
# End Annotation
# --------------------------------
end = df.iloc[-1]

fig.add_annotation(
    x=end["month"],
    y=end["total_folios_crore"],
    text=f'End: {end["total_folios_crore"]:.2f} Cr',
    showarrow=True,
    arrowhead=2
)

fig.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="Total Folios (Crore)",
    height=650
)

# --------------------------------
# Save
# --------------------------------
fig.write_html("reports/charts/eda/folio_growth.html")

try:
    fig.write_image(
        "reports/charts/eda/folio_growth.png",
        width=1400,
        height=700
    )
    print("PNG Saved")
except Exception:
    print("PNG not saved")

print("HTML Saved")
print("reports/charts/eda/folio_growth.html")

print("\nStart Value")
print(start)

print("\nEnd Value")
print(end)