import requests
import pandas as pd
import time

HS_CODE = "6109"
COUNTRIES = {
    "ARE": "UAE",
    "DEU": "Germany",
    "USA": "USA",
    "BGD": "Bangladesh"
}
YEARS = range(2016, 2022)

BASE_URL = "https://comtradeplus.un.org/TradeFlow/Import/HS"

records = []

for reporter_code, country_name in COUNTRIES.items():
    for year in YEARS:
        url = f"{BASE_URL}/{HS_CODE}/{reporter_code}/{year}"
        print(f"Fetching {country_name} - {year}")

        try:
            response = requests.get(url, timeout=20)

            # ❗ CRITICAL CHECKS
            if response.status_code != 200:
                print("  Skipped: HTTP", response.status_code)
                continue

            if "application/json" not in response.headers.get("Content-Type", ""):
                print("  Skipped: Not JSON response")
                continue

            data = response.json()

            if "dataset" not in data or not data["dataset"]:
                print("  Skipped: Empty dataset")
                continue

            for row in data["dataset"]:
                records.append({
                    "year": row.get("year"),
                    "country": country_name,
                    "hs_code": row.get("cmdCode"),
                    "import_value": row.get("primaryValue"),
                    "import_quantity": row.get("qty")
                })

            time.sleep(2)  # VERY IMPORTANT

        except Exception as e:
            print("  Error:", e)

# -------------------------
# CREATE DATAFRAME SAFELY
# -------------------------
if not records:
    raise RuntimeError(
        "No data fetched from UN Comtrade API. "
        "Try fewer years or wait and retry."
    )

df = pd.DataFrame(records)

# CLEANING
df.dropna(subset=["year", "hs_code", "import_value"], inplace=True)
df["year"] = df["year"].astype(int)
df["hs_code"] = df["hs_code"].astype(int)
df["import_value"] = df["import_value"].astype(float)

# Quantity may be missing sometimes
if "import_quantity" in df.columns:
    df["import_quantity"] = pd.to_numeric(df["import_quantity"], errors="coerce")

df.to_csv("trade_data.csv", index=False)

print("\n✅ trade_data.csv created successfully")
print(df.head())
