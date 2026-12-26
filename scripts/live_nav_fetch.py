import pandas as pd
import requests
import os

schemes = {
    "HDFC_Top_100_Direct": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

output_folder = "data/raw/nav_api"
os.makedirs(output_folder, exist_ok=True)

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            df = pd.DataFrame(data["data"])

            filename = os.path.join(output_folder, f"{name}.csv")
            df.to_csv(filename, index=False)

            print(f"✓ Saved {filename}")

        else:
            print(f"Failed : {name}")

    except Exception as e:
        print(e)

print("\nAll NAV data downloaded successfully.")