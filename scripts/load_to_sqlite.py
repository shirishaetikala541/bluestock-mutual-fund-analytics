import pandas as pd
from sqlalchemy import create_engine

print("=" * 60)
print("Loading Cleaned Data into SQLite")
print("=" * 60)

engine = create_engine("sqlite:///data/db/bluestock_mf.db")

datasets = {
    "nav_history": "data/processed/nav_history.csv",
    "investor_transactions": "data/processed/investor_transactions.csv",
    "scheme_performance": "data/processed/scheme_performance.csv",
    "fund_master": "data/processed/fund_master.csv",
    "aum_by_fund_house": "data/processed/aum_by_fund_house.csv",
    "benchmark_indices": "data/processed/benchmark_indices.csv",
    "category_inflows": "data/processed/category_inflows.csv",
    "industry_folio_count": "data/processed/industry_folio_count.csv",
    "monthly_sip_inflows": "data/processed/monthly_sip_inflows.csv",
    "portfolio_holdings": "data/processed/portfolio_holdings.csv"
}

for table_name, file_path in datasets.items():
    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"✅ {table_name:25} Rows Loaded : {len(df)}")

print("\n" + "=" * 60)
print("SQLite Database Loaded Successfully")
print("=" * 60)