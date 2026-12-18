
from pathlib import Path
import requests
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "raw"

SCHEMES = {
    125497: "HDFC Top 100",
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip"
}


def fetch_live_nav():
    DATA_PATH.mkdir(parents=True, exist_ok=True)

    for code, expected_name in SCHEMES.items():
        try:
            url = f"https://api.mfapi.in/mf/{code}"

            response = requests.get(url, timeout=30)
            response.raise_for_status()

            result = response.json()
            actual_name = result["meta"]["scheme_name"]

            df = pd.DataFrame(result["data"])

            df["amfi_code"] = result["meta"]["scheme_code"]
            df["scheme_name"] = actual_name

            df["date"] = pd.to_datetime(
                df["date"], format="%d-%m-%Y"
            )

            df["nav"] = pd.to_numeric(df["nav"])

            df.to_csv(
                DATA_PATH / f"live_nav_{code}.csv",
                index=False
            )

            print("Scheme Code:", code)
            print("Expected Fund:", expected_name)
            print("Actual Fund:", actual_name)
            print("Records:", len(df))
            print("Status: Success")
            print("-" * 60)

        except Exception as e:
            print("Failed:", code, str(e))


if __name__ == "__main__":
    fetch_live_nav()
