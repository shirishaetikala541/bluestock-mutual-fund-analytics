import sqlite3
from pathlib import Path

import pandas as pd


# =====================================================
# PATHS
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
DB_DIR = PROJECT_ROOT / "data" / "db"

DB_PATH = DB_DIR / "bluestock_mf.db"

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_DIR.mkdir(parents=True, exist_ok=True)


# =====================================================
# DISPLAY
# =====================================================

print("=" * 60)
print("BLUESTOCK MUTUAL FUND ANALYTICS ETL")
print("=" * 60)


# =====================================================
# LOAD CSV FILES
# =====================================================

csv_files = sorted(RAW_DATA_DIR.glob("*.csv*"))

if len(csv_files) == 0:
    raise FileNotFoundError("No CSV files found inside data/raw")


print(f"\nDatasets Found : {len(csv_files)}")

for file in csv_files:
    print("✓", file.name)


# =====================================================
# SQLITE
# =====================================================

conn = sqlite3.connect(DB_PATH)


# =====================================================
# CLEANING FUNCTION
# =====================================================

def clean_dataframe(df):

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    for col in df.columns:

        if "date" in col or "month" in col:
            try:
                df[col] = pd.to_datetime(df[col])
            except:
                pass

    object_cols = df.select_dtypes(include="object").columns

    for col in object_cols:
        df[col] = df[col].astype(str).str.strip()

    return df


# =====================================================
# LOAD ONE DATASET
# =====================================================

def process_dataset(file):

    print("\n" + "=" * 60)
    print(file.name)
    print("=" * 60)

    df = pd.read_csv(file)

    print("Rows :", len(df))
    print("Columns :", len(df.columns))

    print("Missing :", df.isna().sum().sum())

    duplicates = df.duplicated().sum()

    print("Duplicates :", duplicates)

    if duplicates > 0:
        df = df.drop_duplicates()

    df = clean_dataframe(df)

    output_path = PROCESSED_DATA_DIR / file.name

    df.to_csv(output_path, index=False)

    table_name = file.stem.lower()

    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

    print("Saved CSV :", output_path.name)
    print("Loaded SQLite :", table_name)

    return df

# =====================================================
# DATA QUALITY REPORT
# =====================================================

def generate_data_quality_report(df, table_name):

    report = {
        "table_name": table_name,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    }

    numeric_cols = df.select_dtypes(include=["number"]).columns

    if len(numeric_cols) > 0:

        print("\nNumeric Columns")

        for col in numeric_cols:

            print(
                f"{col} | "
                f"Min={df[col].min()} | "
                f"Max={df[col].max()} | "
                f"Mean={round(df[col].mean(),2)}"
            )

    return report


# =====================================================
# PROCESS ALL DATASETS
# =====================================================

reports = []

for file in csv_files:

    df = process_dataset(file)

    report = generate_data_quality_report(
        df,
        file.stem
    )

    reports.append(report)


# =====================================================
# SAVE REPORT
# =====================================================

report_df = pd.DataFrame(reports)

report_file = PROCESSED_DATA_DIR / "etl_summary.csv"

report_df.to_csv(
    report_file,
    index=False
)

print("\nETL Summary Saved")

print(report_df)


# =====================================================
# SQLITE TABLES
# =====================================================

print("\nSQLite Tables")

tables = pd.read_sql(
    """
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    ORDER BY name;
    """,
    conn
)

print(tables)


# =====================================================
# RECORD COUNT
# =====================================================

print("\nRecord Count")

for table in tables["name"]:

    count = pd.read_sql(
        f"SELECT COUNT(*) AS total FROM {table}",
        conn
    )

    print(table, ":", count.iloc[0]["total"])

    # =====================================================
# DATABASE INFORMATION
# =====================================================

print("\n" + "=" * 60)
print("DATABASE INFORMATION")
print("=" * 60)

db_size = round(DB_PATH.stat().st_size / (1024 * 1024), 2)

print(f"Database File : {DB_PATH.name}")
print(f"Database Size : {db_size} MB")


# =====================================================
# VERIFY PROCESSED FILES
# =====================================================

print("\nProcessed Files")

processed_files = sorted(PROCESSED_DATA_DIR.glob("*.csv"))

for file in processed_files:
    print(f"✓ {file.name}")


# =====================================================
# FINAL SUMMARY
# =====================================================

print("\n" + "=" * 60)
print("FINAL ETL SUMMARY")
print("=" * 60)

print(f"Datasets Processed : {len(csv_files)}")
print(f"Processed CSVs     : {len(processed_files)}")
print(f"SQLite Tables      : {len(tables)}")
print(f"Summary Report     : {report_file.name}")
print(f"Database           : {DB_PATH.name}")

print("\nETL Pipeline Completed Successfully.")


# =====================================================
# CLOSE DATABASE
# =====================================================

conn.commit()
conn.close()

print("\nSQLite Connection Closed.")
print("=" * 60)
