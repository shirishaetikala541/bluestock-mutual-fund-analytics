import sqlite3
import pandas as pd
import os

db_path = "data/db/bluestock_mf.db"
output_folder = "data/csv"

os.makedirs(output_folder, exist_ok=True)

conn = sqlite3.connect(db_path)

tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
).fetchall()

for table in tables:
    table_name = table[0]
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
    csv_path = os.path.join(output_folder, f"{table_name}.csv")
    df.to_csv(csv_path, index=False)
    print(f"Exported: {table_name}.csv")

conn.close()

print("\n✅ All tables exported successfully!")