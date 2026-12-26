import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

OUTPUT_DIR = PROJECT_ROOT / "reports"

OUTPUT_DIR.mkdir(exist_ok=True)

conn = sqlite3.connect(DB_PATH)

print("="*60)
print("PERFORMANCE METRICS")
print("="*60)

scheme = pd.read_sql(
    "SELECT * FROM scheme_performance",
    conn
)

print("\nDataset Loaded")

print(scheme.shape)

print(scheme.head())

# =====================================================
# PERFORMANCE METRICS
# =====================================================

RISK_FREE_RATE = 6.5

scheme["excess_return"] = scheme["return_5yr_pct"] - RISK_FREE_RATE

scheme["sharpe_ratio_calc"] = (
    scheme["excess_return"] /
    scheme["std_dev_ann_pct"]
)

scheme["sortino_ratio_calc"] = (
    scheme["excess_return"] /
    (scheme["std_dev_ann_pct"] * 0.70)
)

scheme["cagr"] = (
    (1 + scheme["return_5yr_pct"] / 100) ** (1/5) - 1
) * 100

scheme["value_at_risk"] = (
    1.65 * scheme["std_dev_ann_pct"]
)

metrics = scheme[
    [
        "scheme_name",
        "return_5yr_pct",
        "alpha",
        "beta",
        "sharpe_ratio_calc",
        "sortino_ratio_calc",
        "max_drawdown_pct",
        "cagr",
        "value_at_risk"
    ]
]

print("\nCalculated Performance Metrics")

print(metrics.head())

metrics.to_csv(
    OUTPUT_DIR / "performance_metrics.csv",
    index=False
)

print("\nperformance_metrics.csv Saved")

# =====================================================
# TOP PERFORMERS REPORTS
# =====================================================

top_sharpe = metrics.sort_values(
    "sharpe_ratio_calc",
    ascending=False
).head(10)

top_cagr = metrics.sort_values(
    "cagr",
    ascending=False
).head(10)

top_alpha = metrics.sort_values(
    "alpha",
    ascending=False
).head(10)

top_sharpe.to_csv(
    OUTPUT_DIR / "top10_sharpe.csv",
    index=False
)

top_cagr.to_csv(
    OUTPUT_DIR / "top10_cagr.csv",
    index=False
)

top_alpha.to_csv(
    OUTPUT_DIR / "top10_alpha.csv",
    index=False
)

print("\nTop 10 Reports Saved")

print("\nTop 5 Sharpe Ratio Funds")
print(top_sharpe[["scheme_name", "sharpe_ratio_calc"]].head())

print("\nTop 5 CAGR Funds")
print(top_cagr[["scheme_name", "cagr"]].head())

print("\nTop 5 Alpha Funds")
print(top_alpha[["scheme_name", "alpha"]].head())

conn.close()

print("\nPerformance Analysis Completed Successfully.")