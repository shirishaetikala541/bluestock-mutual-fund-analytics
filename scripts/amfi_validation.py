import sqlite3
import pandas as pd

conn = sqlite3.connect("data/db/bluestock_mf.db")

fund_master = pd.read_sql("SELECT DISTINCT amfi_code FROM fund_master", conn)
nav_history = pd.read_sql("SELECT DISTINCT amfi_code FROM nav_history", conn)

missing = set(fund_master["amfi_code"]) - set(nav_history["amfi_code"])

print("=" * 50)
print("AMFI CODE VALIDATION")
print("=" * 50)

print(f"Fund Master Codes : {len(fund_master)}")
print(f"NAV History Codes : {len(nav_history)}")

if len(missing) == 0:
    print("\n✅ All AMFI codes in fund_master exist in nav_history.")
else:
    print("\n❌ Missing AMFI Codes:")
    print(sorted(missing))

print("\nData Quality Summary")
print("--------------------")
print(f"Missing Codes : {len(missing)}")
print("Validation Completed Successfully.")

conn.close()