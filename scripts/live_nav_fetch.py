from pathlib import Path
from datetime import datetime
import pandas as pd
import requests

# --------------------------------------------------
# Project Paths
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_FOLDER = BASE_DIR / "data" / "raw" / "nav_api"
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

LOG_FOLDER = BASE_DIR / "logs"
LOG_FOLDER.mkdir(exist_ok=True)

LOG_FILE = LOG_FOLDER / "nav_fetch.log"

# --------------------------------------------------
# Mutual Fund Scheme Codes
# --------------------------------------------------
schemes = {
    "HDFC_Top_100_Direct": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

print("=" * 50)
print("Bluestock Mutual Fund NAV Auto Fetch")
print("=" * 50)

success = 0
failed = 0

# --------------------------------------------------
# Download NAV Data
# --------------------------------------------------
for name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        df = pd.DataFrame(data["data"])

        filename = OUTPUT_FOLDER / f"{name}.csv"
        df.to_csv(filename, index=False)

        success += 1

        message = (
            f"{datetime.now():%Y-%m-%d %H:%M:%S} "
            f"SUCCESS - {name}"
        )

        print(f"✓ Saved {filename.name}")

        with open(LOG_FILE, "a", encoding="utf-8") as log:
            log.write(message + "\n")

    except Exception as e:

        failed += 1

        message = (
            f"{datetime.now():%Y-%m-%d %H:%M:%S} "
            f"ERROR - {name} - {e}"
        )

        print(f"✗ Failed : {name}")

        with open(LOG_FILE, "a", encoding="utf-8") as log:
            log.write(message + "\n")

# --------------------------------------------------
# Summary
# --------------------------------------------------
print("\n" + "=" * 50)
print("NAV Download Completed")
print("=" * 50)

print(f"Successful : {success}")
print(f"Failed     : {failed}")

print(f"\nCSV Folder : {OUTPUT_FOLDER}")
print(f"Log File   : {LOG_FILE}")